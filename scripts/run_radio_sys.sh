
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/SERVAL_extractions/LHS_2395/results_prebreak/fitsfiles/ --templatefile ../data/templates/hpf/GJ_436/Slope-20190420T072831_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF' LHS_2395

#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/01__GJ_1151/highest_snr/ --templatefile                 /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Ross_128/Slope-20200406T041204_R01.optimal.fits  --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'  GJ_1151
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/02__LHS_2395/highest_snr/ --templatefile                /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Teegarden/Slope-20181127T073914_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'  LHS_2395
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/03__NLTT_24199/highest_snr/ --templatefile              /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Ross_128/Slope-20200406T041204_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'   NLTT_24199
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/04__GJ_450/highest_snr/ --templatefile                  /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/GJ_806/Slope-20191207T012456_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'     GJ_450
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/05__GJ_625/highest_snr/ --templatefile                  /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/GJ_806/Slope-20191207T012456_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'     GJ_625
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/06__2MASS_J09481615+5114518/highest_snr/ --templatefile /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Ross_128/Slope-20200406T041204_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'   2MASS_J09481615+5114518
# Doesn't work
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/07__GJ_3647/highest_snr/ --templatefile                 /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/GJ_699/Slope-20181003T014556_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 400 --fit_trim 30 --inst 'HPF'     GJ_3647
# works
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/08__NLTT_20858/highest_snr/ --templatefile              /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Ross_128/Slope-20200406T041204_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'   NLTT_20858
# works
# python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/09__AD_Leo/highest_snr/ --templatefile                  /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/GJ_699/Slope-20181003T014556_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'     AD_Leo
# Low snr?
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/10__2MASS_J14333139+3417472/highest_snr/ --templatefile /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Teegarden/Slope-20181127T073914_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'  2MASS_J14333139+3417472
# Works
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/11__LSPM_J1024+3902E/highest_snr/ --templatefile        /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Ross_128/Slope-20200406T041204_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'   LSPM_J1024+3902E
# Works
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/12__GJ_412_B/highest_snr/ --templatefile                /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Teegarden/Slope-20181127T073914_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'  GJ_412_B
# Works
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/13__GJ_860_B/highest_snr/ --templatefile                /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/GJ_699/Slope-20181003T014556_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'     GJ_860_B
# Works
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/14__2MASS_J10534129+5253040/highest_snr/ --templatefile /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/GJ_699/Slope-20181003T014556_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'     2MASS_J10534129+5253040
# Works 
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/15__G_240-45_B/highest_snr/ --templatefile              /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Ross_128/Slope-20200406T041204_R01.optimal.fits --sb 'sb22' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF'   G_240-45_B
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/16__GJ_9552/highest_snr/ --templatefile 
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/17__GJ_3861/highest_snr/ --templatefile 
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/18__GJ_3729/highest_snr/ --templatefile 
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R20000_radio_profr --prof 'r' --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/19__GJ_3789/highest_snr/ --templatefile /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/GJ_699/Slope-20181003T014556_R01.optimal.fits --sb 'sb1' --guessvel False --R 20000 --velwidth 400 --fit_trim 30 --inst 'HPF'     GJ_3789
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R30000_radio_profr --prof 'r' --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/19__GJ_3789/highest_snr/ --templatefile /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/GJ_699/Slope-20181003T014556_R01.optimal.fits --sb 'sb1' --guessvel False --R 30000 --velwidth 400 --fit_trim 30 --inst 'HPF'     GJ_3789

































#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio_profr --prof 'r' --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/12__GJ_412_B/highest_snr/ --templatefile                /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Teegarden/Slope-20181127T073914_R01.optimal.fits --sb 'sb1' --guessvel False --R 55000 --velwidth 300 --fit_trim 30 --inst 'HPF'  GJ_412_B
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio_profr --prof 'r' --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/10__2MASS_J14333139+3417472/highest_snr/ --templatefile /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Teegarden/Slope-20181127T073914_R01.optimal.fits --sb 'sb1' --guessvel False --R 55000 --velwidth 400 --fit_trim 30 --inst 'HPF'  2MASS_J14333139+3417472
#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R10000_radio_profr --prof 'r' --inputfolder /Users/gks/Dropbox/mypylib/notebooks/FLASK/01_microblog/app/static/DATA/HPF_RVS_RC/uploading_RC/data/targets/2MASS_J14333139+3417472/results_postbreak/fitsfiles/ --templatefile /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Teegarden/Slope-20181127T073914_R01.optimal.fits --sb 'sb1' --guessvel False --R 10000 --velwidth 400 --fit_trim 30 --inst 'HPF' --overwrite 2MASS_J14333139+3417472


#python ../run_saphires.py --orders 5 6 16 17 --savefolder results_hpf_561617_R55000_radio_profr --prof 'r' --inputfolder /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/SERVAL_extractions/GJ_412_B/results_prebreak/fitsfiles/ --templatefile /Users/gks/Dropbox/mypylib/notebooks/GIT/radio/flask/app/static/data/hpf_data/fcal/Teegarden/Slope-20181127T073914_R01.optimal.fits --sb 'sb1' --guessvel False --R 55000 --velwidth 200 --fit_trim 30 --inst 'HPF' --overwrite GJ_412_B