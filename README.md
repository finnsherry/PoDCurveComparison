[![DOI](https://zenodo.org/badge/1279255636.svg)](https://doi.org/10.5281/zenodo.21771170)
# About
Code and data accompanying "Evaluation of AI-based Visual Crack Detection in Steel Bridges Using Probability of Detection" [[1]](#1).

# Inspection method comparison framework
The primary contribution of [[1]](#1) is a framework to allow for the quantitative comparison of different inspection methods for e.g. crack detection in steel bridges. In the next sections, we 
- describe how to structure inspection data in order to use our code on your inspection method, and 
- explain the contents of the scripts and notebooks that are relevant to the comparison framework.

## Data for fitting PoD models
The notebooks in this repository (described below) determine PoD curves from inspection data. One can provide one's own inspection method data; to be able to run the notebooks as is, this should be Excel `.xlsx` files, containing at least the following columns: 
- `data_statistics.ipynb`: `length_mm`, `length_pix`, `tp_probs`, `fp_probs`, and `Detection_hit_miss`. 
- `general_pod.ipynb`: `length_mm` and `Detection_hit_miss`. 
- `resolution_effect.ipynb`: `length_mm`, `length_pix`, and `Detection_hit_miss`. 

The column `length_mm` gives the length of the crack in millimetres; `length_pix` gives the length of the crack in pixels; `tp_probs` gives the detection score of any bounding box considered sufficiently close to the ground truth bounding box; `fp_probs` gives the detection score of any bounding box considered sufficiently far away from the ground truth bounding box; `Detection_hit_miss` gives the highest detection score among all of the bounding box considered sufficiently close to the ground truth bounding box.

In the showcase of our method, we apply a computer vision based crack detection method to images from the "Cracks in Steel Bridges" (CSB) dataset [[2]](#2).
This method is described in the `Faster-RCNN/` directory.

We investigate the influence of image resolution using a binning approach, which requires ~60 samples in each bin for a good quality fit.
`pod_data_original.xlsx` contains the detection results of the computer vision method on CSB images with known crack length, as well as versions that have been downsampled by a factor 2 and factor 4.
`bin_dataset.py` takes a single version of each image in such a way that each of the bins contains ~60 samples.
The result is stored in `pod_data_binned.xlsx`, which is used throughout our analysis.

## Contents of notebooks
- `pod_models.py`: Basic functions to define, fit, and test the PoD models.
- `data_statistics.ipynb`: Exploration of the data statistics. Used to generate Figs. 2, 4, 5, 12 in [[1]](#1).
- `general_pod.ipynb`: Fit the crack length PoD curve model on our CV method's inspection capability, determine confidence bounds, and compare to the PoD curves from the DNVGL recommendation [[3]](#3) and determined by Campbell et al. [[4]](#4). Used to generate Fig. 6 in [[1]](#1).
- `resolution_effect.ipynb`: Fit the crack length and resolution curve models, using the parametric and the binning approach, on our CV method's inspection capability and compare to the PoD curves from the DNVGL recommendation [[3]](#3) and determined by Campbell et al. [[4]](#4). Used to generate Figs. 13, 14, 15 in [[1]](#1).
- `MC_sim.ipynb`: Apply comparison framework Alg. 1 from [[1]](#1) to the PoD curves fitted in `general_pod.ipynb` and `resolution_effect.ipynb` and the PoD curves from the DNVGL recommendation [[3]](#3) and determined by Campbell et al. [[4]](#4). Used to generate Figs. 7, 8, 9, 16, 17, A.18-A.29, Tabs. 1-3.

## Reproducing
The experimental results in [[1]](#1) were achieved using:
- `python 3.14.4`
- `numpy 2.5.2`
- `pandas 3.0.6`
- `scikit-learn 1.9.0`
- `scipy 1.18.0`

# Cite
If you use this code in your own work, please cite our paper:

<a id="1">[1]</a> Kompanets, A., Sherry, F.M., Duits, R., Leonetti, D., Snijder, H.H. "Evaluation of AI-based Visual Crack Detection in Steel Bridges Using Probability of Detection." arXiv preprint (2026). https://doi.org/10.48550/arXiv.2608.17726
```
@article{Kompanets2026EvaluationDetection,
  title       = {Evaluation of {AI}-based Visual Crack Detection in Steel Bridges Using Probability of Detection},
  author      = {Kompanets, Andrii and Sherry, Finn M. and Duits, Remco and Leonetti, Davide and Snijder, H.H. (Bert)},
  journal     = {arXiv preprint},
  year        = {2026},
  pages       = {1--40},
  doi         = {10.48550/arXiv.2608.17726},
}
```

We use the Cracks in Steel Bridges (CSB) dataset:

<a id="2">[2]</a> Kompanets, A., Leonetti, D., Duits, R., Snijder, H.H. "Cracks in Steel Bridges (CSB) dataset." Version 1. 4TU.ResearchData (2024). https://doi.org/10.4121/6162a9b6-2a20-4600-8207-e9dcd53a264a
```
@misc{CSB_dataset,
  author        = {Kompanets, Andrii and Leonetti, Davide and Duits, Remco and Snijder, H.H. Bert},
  title         = {Cracks in {S}teel {B}ridges {(CSB)} dataset},
  year          = {2024},
  howpublished  = {4TU.ResearchData},
  version       = {1},
  doi           = {10.4121/6162a9b6-2a20-4600-8207-e9dcd53a264a}
}
```

We compare to the PoD curve in the DNVGL recommendation:

<a id="3">[3]</a> DNV GL. "Probabilistic Methods for Planning of Inspection for Fatigue Cracks in Offshore Structures." (DNVGL-RP-C210, 2015). https://www.dnv.com/energy/standards-guidelines/dnv-rp-c210-probabilistic-methods-for-planning-of-inspection-for-fatigue-cracks-in-offshore-structures/
```
@techreport{DNVGL_RP_C210_2015,
  title        = {Probabilistic Methods for Planning of Inspection for Fatigue Cracks in Offshore Structures},
  institution  = {{DNV GL}},
  number       = {DNVGL-RP-C210},
  type         = {Recommended Practice},
  year         = {2015},
  url          = {https://www.dnv.com/energy/standards-guidelines/dnv-rp-c210-probabilistic-methods-for-planning-of-inspection-for-fatigue-cracks-in-offshore-structures/},
}
```

We also compare to the PoD curve measured by Campbell et al:

<a id="4">[4]</a> Campbell, L.E., Snyder, L.R., Whitehead, J.M., Connor, R.J., Lloyd, J.B. "Probability of Detection Study for Visual Inspection of Steel Bridges: Volume 2—Full Project Report." Indiana Dept. of Transportation (2019). https://doi.org/10.5703/1288284317104
```
@techreport{Connor2019ProbabilityReport,
  title         = {Probability of {D}etection {S}tudy for {V}isual {I}nspection of {S}teel {B}ridges: {V}olume 2—{F}ull {P}roject {R}eport},
  author        = {Campbell, Leslie E. and Snyder, Luke R. and Whitehead, Julie M. and Connor, Robert J. and Lloyd, Jason B.},
  year          = {2019},
  institution   = {Indiana Dept. of Transportation},
  doi           = {10.5703/1288284317104}
}
```
