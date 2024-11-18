#python ../saphires/run_bf.py --orders 2 0 --savefolder results_apogee_20_R30000 --inputfolder ../data/spectra/GJ_3729/ --templatefile ../data/GJ_1151/apVisit-dr17-10507-58136-070.fits --sb 'sb22' --guessvel False --R 30000 --velwidth 400 --fit_trim 30 --inst 'APOGEE' GJ_3729
#python ../run_saphires.py --orders 2 0 --savefolder results_script_20_R30000 --inputfolder ../data/example/apogee/2M21234344+4419277/ --templatefile ../data/templates/GJ_1151/apVisit-dr17-10507-58136-070.fits --sb 'sb22' --guessvel -20 50 --R 30000 2M21234344+4419277
#python ../run_saphires.py --orders 2 0 --savefolder results_script_20_R30000 --inputfolder ../data/example/apogee/2M17204248+4205070/ --templatefile ../data/templates/GJ_1151/apVisit-dr17-10507-58136-070.fits --sb 'sb22' --R 30000 2M17204248+4205070

#python ../run_saphires.py --orders 2 1 0 --savefolder results_script_20_R30000 --inputfolder ../data/example/apogee/2M06115599+3325505/ --templatefile ../data/templates/GJ_1151/apVisit-dr17-10507-58136-070.fits --sb 'sb22' --R 30000 2M06115599+3325505

#python ../run_saphires.py --orders 2 1 0 --savefolder results_script_20_R30000 --inputfolder ../data/apogee/2M14362130+5733384/ --templatefile ../data/templates/GJ_1151/apVisit-dr17-10507-58136-070.fits --sb 'sb22' --R 30000 2M14362130+5733384


# HD
#python ../run_saphires.py --orders 2 1 0 --savefolder results_script_20_R30000_t2 --inputfolder ../data/apogee/2M14362130+5733384/ --templatefile ../data/templates/HD_128717/apVisit-dr17-8964-57505-165.fits --sb 'sb22' --R 30000 2M14362130+5733384
#python ../run_saphires.py --orders 2 1 0 --savefolder results_script_20_R30000_t2 --inputfolder ../data/apogee/2M14362130+5733384/ --templatefile ../data/templates/HD_128717/apVisit-dr17-8964-57505-165.fits --sb 'sb22' --R 30000 2M14362130+5733384

# 2M13151980+2959177
#python ../run_saphires.py --orders 2 1 0 --savefolder results_script_20_R30000_t2 --inputfolder ../data/apogee/2M13151980+2959177/ --templatefile ../data/templates/GJ_1151/apVisit-dr17-10507-58136-070.fits --sb 'sb22' --R 30000 2M13151980+2959177

python ../run_saphires.py --orders 2 1 0 --savefolder results_script_210_R30000 --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/apogee/data/GJ_3789/ --templatefile ../data/templates/GJ_1151/apVisit-dr17-10507-58136-070.fits --sb 'sb22' --R 30000 --inst 'APOGEE' --overwrite GJ_3789
