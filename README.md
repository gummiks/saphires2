# SAPHIRES2

A modification of SAPHIRES (Stellar Analysis in Python for HIgh REsolution Spectroscopy)
[![DOI](https://zenodo.org/badge/183699708.svg)](https://zenodo.org/badge/latestdoi/183699708)
to work for APOGEE / HPF spectra to calculate broadening functions.

Currently the code takes in a series of .fits files and compares them to an as-observed slowly rotating template spectrum of a similar spectral type to calculate broadening functions.

## Installation

```
git clone git@github.com:gummiks/saphires2.git
cd saphires2
python setup.py install
```

You will also need to install:
- crosscorr: https://github.com/gummiks/crosscorr
- hpfspec: https://github.com/gummiks/hpfspec
- pydl: (pip install pydl)


## Usage
Try running the scripts in the scripts/ directory.

Try running with:
```
 cd scripts/
 ./run_example_apogee.sh
```
This should generate a folder called output/targetname/ with the results.

Also take a look at the notebooks/ directory for some examples of working with APOGEE spectra.

## Downloading APOGEE data
APOGEE data can be downloaded from here: https://dr17.sdss.org/infrared/spectrum/search

A few notes:
- Put star name in APOGEE ID (e.g., 2M06115599+3325505)
- Then look at 'Visits' tab to see the number of spectra / visits available.
- I usually download spectra by hitting the 'Download Visits (wget)' button, which dowloads a .txt file that you can use to download the spectra using wget e.g., with (wget -i download_visits_url.txt)
- Further info here: 
- https://www.sdss4.org/dr17/irspec/spectro_data/
- https://www.sdss4.org/dr17/irspec/apred/

Example spectra and template APOGEE spectra are in the data/ directory.
The target examples are M dwarfs that were studied in Skinner et al. 2018 (https://ui.adsabs.harvard.edu/abs/2018AJ....156...45S/abstract).

## LS files
The LS files are files that are read in by the code to tell which files and regions to analyze. Example is:
```
/Users/gks/Dropbox/mypylib/notebooks/GIT/saphires2/data/example/apogee/2M21234344+4419277/apVisit-dr17-6085-56261-117.fits 2 15210-15780
/Users/gks/Dropbox/mypylib/notebooks/GIT/saphires2/data/example/apogee/2M21234344+4419277/apVisit-dr17-6085-56261-117.fits 0 16500-16900

/Users/gks/Dropbox/mypylib/notebooks/GIT/saphires2/data/example/apogee/2M21234344+4419277/apVisit-dr17-6085-56479-118.fits 2 15210-15780
/Users/gks/Dropbox/mypylib/notebooks/GIT/saphires2/data/example/apogee/2M21234344+4419277/apVisit-dr17-6085-56479-118.fits 0 16500-16900
```

You could simply comment out different lines there and those won't be analyzed. They follow a format of: filename, order, wavelength range within that order in Angstroms.

Note for APOGEE, currently the orders need to be in decreasing order (we should fix that).

## Further notes

You can see the documentation for the original SAPHIRES code here: [documentation](https://saphires.readthedocs.io/en/latest/index.html).

## Notes on HPF
If having issues, then try changing:
- '--velwidth 300' # try changing values somewhere from 100 to 1000
- 'thres = np.percentile(_y,95)' in bf.py # might need to increase the threshold on this if only really one peak, try to make e.g., 99.5 or something
- Try removing low SNR observations
- Currently only implemented for 4 HPF orders
- 

# Todo
- Add further documentation strings
- Add more robust RV peak finding algorithm
- Improve RV error estimate (currently just STD of the three orders in APOGEE, which is not the best)
- Implement functionality to fix the amplitude of the broadening function to help with cases when there is only a single peak
- Perform further characterization of performance on different orders
- Improve peak finding / fitting algorithm (can sometimes not find the peaks and fit properly)