# SAPHIRES2

A modification of SAPHIRES (Stellar Analysis in Python for HIgh REsolution Spectroscopy)
[![DOI](https://zenodo.org/badge/183699708.svg)](https://zenodo.org/badge/latestdoi/183699708)
to work for APOGEE / HPF spectra to calculate broadening functions.

## Installation

```
python setup.py install
```


## Usage
Try running the scripts in the scripts/ directory.

## Notes
APOGEE data can be downloaded from here: https://dr17.sdss.org/infrared/spectrum/search

A few notes:
- Put star name in APOGEE ID (e.g., 2M06115599+3325505)
- Then look at 'Visits' tab to see the number of spectra / visits available.
- I usually download spectra by hitting the 'Download Visits (wget)' button, which dowloads a .txt file that you can use to download the spectra using wget e.g., with (wget -i download_visits_url.txt)
- Further info here: 
- https://www.sdss4.org/dr17/irspec/spectro_data/
- https://www.sdss4.org/dr17/irspec/apred/

## Further notes

You can see the documentation for the original SAPHIRES code here: [documentation](https://saphires.readthedocs.io/en/latest/index.html).
