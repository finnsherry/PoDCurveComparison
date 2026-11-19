import numpy as np
import pandas as pd
from scipy.optimize import Bounds, LinearConstraint, milp


def load(path, versions, bin_edges):
    """Read the dataset and label every row with its image, version and bin.

    Rows are expected in consecutive groups, one group per image, ordered as
    `versions`. Bins are on the resolution length_pix / length_mm (pixels per
    mm), numbered from 1. Returns the data and the labels as separate frames.
    """
    data = pd.read_excel(path)
    data = data.loc[:, ~data.columns.str.startswith("Unnamed")]

    n_images, rest = divmod(len(data), len(versions))
    if rest:
        raise ValueError(f"Expected rows in groups of {len(versions)}: {versions}")

    resolution = data["length_pix"] / data["length_mm"]
    labels = pd.DataFrame({
        "image_id": np.arange(len(data)) // len(versions),
        "version": np.tile(versions, n_images),
        "bin": pd.cut(resolution, bin_edges, labels=False, right=False) + 1,
    }, index=data.index)
    return data, labels


def one_version_per_image(labels):
    """Constraint: exactly one row is selected for every image."""
    A = pd.get_dummies(labels["image_id"], dtype=float).T.to_numpy()
    return LinearConstraint(A, 1, 1)


def cell_counts_match(labels, targets):
    """Constraint: every (bin, version) cell gets exactly its target count."""
    cells = [(b, v) for b in targets.index for v in targets.columns]
    A = np.array([
        ((labels["bin"] == b) & (labels["version"] == v)).to_numpy(dtype=float)
        for b, v in cells
    ])
    counts = np.array([targets.at[b, v] for b, v in cells])
    return LinearConstraint(A, counts, counts)


def tiebreak_cost(labels):
    """Several selections meet the constraints. For reproducibility, prefer
    keeping the original version of later images."""
    is_original = labels["version"] == "original"
    return -(is_original * labels["image_id"]).to_numpy(dtype=float)


def select(labels, targets):
    """Solve for the selection as a 0/1 integer program; return a boolean mask."""
    res = milp(
        c=tiebreak_cost(labels),
        integrality=np.ones(len(labels)),
        bounds=Bounds(0, 1),
        constraints=[one_version_per_image(labels),
                     cell_counts_match(labels, targets)],
    )
    if not res.success:
        raise RuntimeError(f"No selection meets the targets: {res.message}")
    return np.rint(res.x).astype(bool)


def count_cells(labels, targets):
    """Number of rows per (bin, version), laid out like `targets`."""
    return (pd.crosstab(labels["bin"], labels["version"])
            .reindex(index=targets.index, columns=targets.columns, fill_value=0))


def main(input_path="pod_data_original.xlsx", output_path="pod_data_binned.xlsx"):
    bin_edges = [-np.inf, 1, 2, 4, np.inf]
    # Rows to select per resolution bin (index) and version (columns).
    targets = pd.DataFrame(
        {"original": [5, 6, 0, 59],
         "x2":       [10, 0, 0, 0],
         "x4":       [45, 54, 60, 0]},
        index=pd.Index(range(1, len(bin_edges)), name="bin"),
    ).rename_axis(columns="version")

    data, labels = load(input_path, list(targets.columns), bin_edges)
    picked = labels[select(labels, targets)]

    counts = count_cells(picked, targets)
    assert picked["image_id"].is_unique
    assert len(picked) == labels["image_id"].nunique()
    assert (counts.to_numpy() == targets.to_numpy()).all()

    order = picked.sort_values(["bin", "image_id"]).index
    data.loc[order].to_excel(output_path, index=False)

    counts["total"] = counts.sum(axis=1)
    print(counts)
    print(f"Wrote {len(order)} rows to {output_path}")


if __name__ == "__main__":
    main()
