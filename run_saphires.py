import saphires as saph
import astropy.io.fits
import astropy.io.fits as pyfits
from saphires import utils
import saphires.io
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os
import argparse
import glob
import matplotlib
import sys
import hpfspec
import pdb

OUTDIR = '../output/'

def prepare_hpf_lsfiles(targetfolder,tempfile,orders,savename_targ,savename_temp,overwrite=False,snmin=10):
    """
    Prepare ls files for HPF spectra

    INPUT:
        targetfolder: folder with HPF spectra
        tempfile: path to template spectrum
        orders: [2,1,0]
        savename_targ:
        savename_temp:
        overwrite: bool

    EXAMPLE:
        prepare_hpf_lsfiles('/Users/gks/Dropbox/mypylib/notebooks/GIT/apogee/data/skinner_paper/2M06115599+3325505',
                       '/Users/gks/Dropbox/mypylib/notebooks/GIT/apogee/data/GJ_1151/apVisit-dr17-10507-58136-070.fits',
                       [2,1,0],
                       '/Users/gks/Dropbox/mypylib/notebooks/GIT/saphires_repo/OUTPUT/2M06115599+3325505/results/targ.txt',
                       '/Users/gks/Dropbox/mypylib/notebooks/GIT/saphires_repo/OUTPUT/2M06115599+3325505/results/temp.txt')
    NOTES:
        orders need to be in decreasing order (should fix)
    """
    # HPF
    # 5, 6, 16, 17
    orders_all = np.array([4,5,6,16,17])
    w_range_targ = np.array(['8540-8640','8665-8762','8790-8885','10281-10385','10460-10560'])
    w_range_temp = np.array(['8540-8640','8658-8768','8789-8886','10280-10386','10459-10561'])
    oind = np.array([np.where(o==orders_all)[0][0] for o in orders])
    w_range_targ = w_range_targ[oind]
    w_range_temp = w_range_temp[oind]
    #w_range_targ = np.array(['15210-15780', '15940-16240', '16500-16900'])
    #w_range_temp = np.array(['15180-15770', '15930-16250', '16490-16910'])
    #w_range_targ = w_range_targ[orders[::-1]]
    #w_range_temp = w_range_temp[orders[::-1]]

    # Read in files
    files = sorted(glob.glob(targetfolder+'/*.fits'))
    files = np.array([os.path.abspath(f) for f in files])
    print('Found {} files'.format(len(files)))
    HLS = hpfspec.HPFSpecList(filelist=files)
    sn18 = np.array(HLS.sn18)
    print(sn18)
    mm = sn18 > snmin
    print('Found {} files < {}. Removing'.format(np.sum(~mm),snmin))
    files = files[mm]
    #pdb.set_trace()

    tempfile = os.path.abspath(tempfile)

    if os.path.exists(savename_targ) == False:
        saph.utils.save_filenames_to_lsfile(files,orders,w_range_targ,ls_file=savename_targ)
    else:
        print('File {} exists'.format(savename_targ))
        if overwrite:
            print('Overwriting')
            saph.utils.save_filenames_to_lsfile(files,orders,w_range_targ,ls_file=savename_targ)
        else:
            print('Not overwriting')
    
    print('Saved to {}'.format(savename_targ))
    saph.utils.save_filenames_to_lsfile([tempfile],orders,w_range_temp,ls_file=savename_temp)
    print('Saved to {}'.format(savename_temp))

def prepare_apogee_lsfiles(targetfolder,tempfile,orders,savename_targ,savename_temp,overwrite=False):
    """
    Prepare ls files for APOGEE spectra

    INPUT:
        orders: [2,1,0]

    EXAMPLE:
        prepare_apogee_lsfiles('/Users/gks/Dropbox/mypylib/notebooks/GIT/apogee/data/skinner_paper/2M06115599+3325505',
                       '/Users/gks/Dropbox/mypylib/notebooks/GIT/apogee/data/GJ_1151/apVisit-dr17-10507-58136-070.fits',
                       [2,1,0],
                       '/Users/gks/Dropbox/mypylib/notebooks/GIT/saphires_repo/OUTPUT/2M06115599+3325505/results/targ.txt',
                       '/Users/gks/Dropbox/mypylib/notebooks/GIT/saphires_repo/OUTPUT/2M06115599+3325505/results/temp.txt')
    """
    # APOGEE
    w_range_targ = np.array(['15210-15780', '15940-16240', '16500-16900'])
    w_range_temp = np.array(['15180-15770', '15930-16250', '16490-16910'])
    print(orders)
    print(orders[::-1])
    w_range_targ = w_range_targ[orders[::-1]]
    w_range_temp = w_range_temp[orders[::-1]]

    # Read in files
    files = sorted(glob.glob(targetfolder+'/*.fits'))
    files = [os.path.abspath(f) for f in files]
    print('Found {} files'.format(len(files)))

    tempfile = os.path.abspath(tempfile)

    if os.path.exists(savename_targ) == False:
        saph.utils.save_filenames_to_lsfile(files,orders,w_range_targ,ls_file=savename_targ)
    else:
        print('File {} exists'.format(savename_targ))
        if overwrite:
            print('Overwriting')
            saph.utils.save_filenames_to_lsfile(files,orders,w_range_targ,ls_file=savename_targ)
        else:
            print('Not overwriting')
    
    print('Saved to {}'.format(savename_targ))
    saph.utils.save_filenames_to_lsfile([tempfile],orders,w_range_temp,ls_file=savename_temp)
    print('Saved to {}'.format(savename_temp))

def run_bf_target(targetfolder,targetname,tempfile,dir_save,inst,orders=[2,1,0],R=55000,p_rv=[5,-50],
                  plot_wilson=True,vel_width=500,fit_trim=20,sb='sb22',prof='g',overwrite=True,snmin=10):
    """
    Run bf on target for a given ls_target file and ls_temp file

    INPUT:
        targetfolder: folder with APOGEE spectra
        targetname: name of target
        tempfile: template file
        dir_save: directory to save results
        inst: instrument (APOGEE or HPF)
        orders: [2,1,0] (note needs to be decreasing for APOGEE, but increasing for HPF; should fix)
        R: resolution
        p_rv: [5,-50] (RV prior)
        plot_wilson: True, plot wilson plot
        vel_width: 500 (velocity width)
        fit_trim: 20 number of pixels to trim in Gaussian fit
        sb: 'sb2' or 'sb1' (single or binary)

    EXAMPLE:
        run_bf_target(targetfolder='../data/skinner_paper/2M06115599+3325505',
                        targetname='2M06115599+3325505',
                        tempfile='../data/GJ_1151/apVisit-dr17-10507-58136-070.fits',
                        orders = [2,1,0],
                        dir_save='results')
    """
    # -----------------------
    # Files
    # -----------------------
    dir_save_abs = os.path.join(OUTDIR,targetname,dir_save)
    utils.make_dir(dir_save_abs)
    dir_save_bf = os.path.join(dir_save_abs,'0_bf')
    utils.make_dir(dir_save_bf)
    dir_save_spectra = os.path.join(dir_save_abs,'0_spectra')
    utils.make_dir(dir_save_spectra)
    filename_plot_wilson1 = os.path.join(dir_save_abs,'{}_wilson_plot1.png'.format(targetname))
    filename_plot_wilson2 = os.path.join(dir_save_abs,'{}_wilson_plot2.png'.format(targetname))
    filename_rv = os.path.join(dir_save_abs,'{}_rv.png'.format(targetname))
    filename_df_unbin = os.path.join(dir_save_abs,'{}_rv_unbin.csv'.format(targetname))
    filename_df_bin = os.path.join(dir_save_abs,'{}_rv_bin.csv'.format(targetname))
    filename_targ_ls = os.path.join(dir_save_abs,'{}_ls.txt'.format(targetname))
    filename_temp_ls = os.path.join(dir_save_abs,'template_ls.txt')
    # -----------------------
    if inst=='HPF':
        prepare_hpf_lsfiles(targetfolder,
                            tempfile,
                            orders,
                            savename_targ=filename_targ_ls,
                            savename_temp=filename_temp_ls,
                            overwrite=overwrite,
                            snmin=snmin)
    elif inst=='APOGEE':
        prepare_apogee_lsfiles(targetfolder,
                               tempfile,
                               orders,
                               savename_targ=filename_targ_ls,
                               savename_temp=filename_temp_ls,
                               overwrite=overwrite)
    else:
        print('Inst {} not implemented'.format(inst))
        sys.exit()

    tar,tar_spec = saphires.io.read_ms_hpf(filename_targ_ls,header_wave=inst,combine_all=False,targetname=targetname)
    temp = saphires.io.read_ms_hpf(filename_temp_ls,header_wave=inst,temp=True)
    tar_spec = saph.utils.prepare(tar,tar_spec,temp)#,trim_style='lin',cr_trim=-np.inf)
    tar_spec = saph.bf.compute(tar,tar_spec,vel_width=vel_width)
    tar_spec = saph.bf.analysis(tar,tar_spec,R=R,sb=sb,single_plot=True,p_rv=p_rv,fit_trim=fit_trim,prof=prof)
    saph.utils.plot_target_template(tar,tar_spec,temp,savedir=dir_save_spectra)
    if sb=='sb22':
        saph.utils.plot_bfs(tar,tar_spec,title='Object={}'.format(targetname),savedir=dir_save_bf)
    elif sb=='sb1':
        saph.utils.plot_bfs_sb1(tar,tar_spec,title='Object={}'.format(targetname),savedir=dir_save_bf)
    else:
        print('no plotting of BFs')

    fig, ax = plt.subplots()

    df_unbin, df_bin = saph.utils.df_from_tarspec(tar,tar_spec,inst=inst,targetname=targetname,sb=sb)
    saph.utils.plot_rvs(df_unbin,df_bin,savename=filename_rv,sb=sb)
    ax.set_title('Inst={}, Target={}'.format(inst,targetname))

    try:
        if plot_wilson:
            print('Plotting Wilson')
            saph.utils.wilson_mass_ratio(df_unbin.bf_rv1.values,df_unbin.bf_rv2.values,plot=True,savename=filename_plot_wilson1,bjd=df_unbin.bjd.values)
            saph.utils.wilson_mass_ratio(df_bin.rv1.values,df_bin.rv2.values,plot=True,savename=filename_plot_wilson2,bjd=df_bin.bjd.values)
    except Exception as e:
        print('Error with Wilson plot')
        print(e)

    df_unbin.to_csv(filename_df_unbin,index=False)
    print('Saved to ',filename_df_unbin)
    df_bin.to_csv(filename_df_bin,index=False)
    print('Saved to ',filename_df_bin)


if __name__=="__main__":
    #matplotlib.use("agg")
    matplotlib.use("qtagg")

    parser = argparse.ArgumentParser(description='Run BFs on a given target')
    parser.add_argument("Object",type=str,help="Name of object, needs to be SIMBAD/TIC Queryable")
    parser.add_argument("--inputfolder",type=str,default="",help="Specify input foldername which has .fits files to analyze")
    parser.add_argument("--sb",type=str,default="sb22",help="Type of extraction 'sb1', 'sb2', 'sb22'") 
    # sb1 is one Gaussian line mode
    # sb2 is two Gaussian line mode
    # sb22 is two Gaussian line mode, but tries using a peak-finding algorithm to find the peaks
    # Currently have only tested the sb2 and sb22 modes
    parser.add_argument("--templatefile",type=str,default="",help="Specify input template filename")
    parser.add_argument("--savefolder",type=str,default="results",help="Specify foldername to save (e.g. results_123)")
    parser.add_argument("--orders",type=int,default=[2,1,0],help="Orders to use for RV extraction, e.g., --orders 2 1 0 for APOGEE",nargs='+')
    parser.add_argument("--R",type=float,default=55000,help="Resolution")
    parser.add_argument("--guessvel",default=[5,-50],help="Initial guess for Gaussian fit (note, this is not used if in SB22 mode, which tries finding the peaks with a peak-finding algorithm)",nargs='+')
    parser.add_argument("--velwidth",type=int,default=500,help="Velocity range to calculate broadening functions")
    parser.add_argument("--fit_trim",type=int,default=20,help="Number of indices on left/right to trim for Gaussian fits (edges noisy)")
    parser.add_argument("--snmin",type=float,default=5,help="Min SNR")
    parser.add_argument("--inst",type=str,default='APOGEE',help="Instrument, 'HPF', 'APOGEE'")
    parser.add_argument("--prof",type=str,default='g',help="Prof: 'g' or 'r'")
    parser.add_argument("--overwritels",action='store_true',default=False,help="Overwrite ls target file (if exists already from a previous run)")
    
    args = parser.parse_args()
    if len(args.guessvel) == 1:
        args.guessvel = args.guessvel[0]
    print(args.guessvel)
    #sys.exit()

    # Main method
    run_bf_target(targetfolder=args.inputfolder,
                  targetname=args.Object,
                  tempfile=args.templatefile,
                  inst=args.inst,
                  orders = args.orders,
                  dir_save=args.savefolder,
                  R=args.R,
                  p_rv=args.guessvel,
                  prof=args.prof,
                  plot_wilson=True,
                  vel_width=args.velwidth,
                  fit_trim = args.fit_trim,
                  sb=args.sb,
                  overwrite=args.overwritels,
                  snmin=args.snmin)

