import astropy.io.fits
import hpfspec
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def invert_by_row(x):
    xx = np.copy(x)
    for i in range(len(x)):
        xx[i] = x[i][::-1]
    return xx

class APSpec(object):

    def __init__(self,filename,targetname='',verbose=True,mask=True):
        """
        Read in an APOGEE spectrum (ApVisit) file.

        NOTES:
            https://data.sdss.org/datamodel/files/APOGEE_REDUX/APRED_VERS/visit/TELESCOPE/FIELD/PLATE_ID/MJD5/apVisit.html
            astropylib.spec_help.calculate_ccf_from_template??

        EXAMPLE:
            AP = APSpec(files[0])#,targetname='GJ_4113')
            fig, ax = plt.subplots()
            AP.plot_order(0,ax=ax)
            AP.plot_spectrum()
        """
        self.filename = filename
        self.basename = os.path.basename(filename)
        self.hdu = astropy.io.fits.open(self.filename)
        self.header = self.hdu[0].header
        self.f = invert_by_row(self.hdu[1].data) # flux, 'Flux (10^-17 erg/s/cm^2/Ang)'
        self.e = invert_by_row(self.hdu[2].data) # error, 'Flux (10^-17 erg/s/cm^2/Ang)'
        self.m = invert_by_row(self.hdu[3].data) # bitwise mask
        self.w = invert_by_row(self.hdu[4].data) # wavelength, 'Wavelength (Ang)'
        if mask:
            print('Masking bad pixels:')
            print('Order 0: masking {}/{} pixels'.format((self.m[0]>0).sum(),self.m.shape[1]))
            print('Order 1: masking {}/{} pixels'.format((self.m[1]>0).sum(),self.m.shape[1]))
            print('Order 2: masking {}/{} pixels'.format((self.m[2]>0).sum(),self.m.shape[1]))
            self.f[self.m>0] = np.nan
            self.e[self.m>0] = np.nan
        self.f_sky  = invert_by_row(self.hdu[5].data) # sky
        self.e_sky  = invert_by_row(self.hdu[6].data) # sky error
        self.f_tell = invert_by_row(self.hdu[7].data) # telluric
        self.e_tell = invert_by_row(self.hdu[8].data) # telluric error

        self.w_coeff = self.hdu[9].data # wavelength coefficients
        self.lsf_coeff = self.hdu[10].data # LSF coefficients

        self.exptime = self.header['EXPTIME']
        self.dateobs = self.header['DATE-OBS']
        self.object = self.header['OBJID']
        self.twomassname = self.object.replace('2M','2MASS_J')
        self.snr = self.header['SNR']
        self.jd_midpoint = self.header['JD-MID']

        if targetname=='':
            targetname = self.twomassname
        self.target = hpfspec.target.Target(targetname,verbose=verbose,obsname='APO')
        self.bjd, self.berv = self.target.calc_barycentric_velocity(self.jd_midpoint,obs='APO')
        self.redshift()

    def plot_order(self,o,ax=None,shifted=False):
        """
        Plot a single order of the spectrum

        INPUT:
            o: order number
            ax: matplotlib axis
            shifted: if True, plot the spectrum in the barcentric frame
        """
        if ax is None:
            fig, ax = plt.subplots()
        if shifted:
            w = self.w_shifted[o]
        else:
            w = self.w[o]
        ax.plot(w,self.f[o])
        ax.set_title('{}, Order {}'.format(self.twomassname,o))
        ax.set_xlabel('Wavelength [A]')
        ax.set_ylabel('Flux (10^-17 erg/s/cm^2/Ang)')

    def plot_spectrum(self,ax=None,shifted=False):
        if ax is None:
            fig, ax = plt.subplots()
        for o in range(len(self.w)):
            self.plot_order(o,ax=ax,shifted=shifted)
        ax.set_xlabel('Wavelength [A]')
        ax.set_ylabel('Flux (10^-17 erg/s/cm^2/Ang)')
        ax.set_title('{}, Spectrum'.format(self.twomassname))

    def redshift(self,berv=None,rv=None):
        """
        Redshift spectrum correcting for both berv and rv

        INPUT:
            berv: barycentric RV in km/s
            rv: absolute rv in km/s

        OUTPUT:
            None, sets self.w_shifted and self.rv accordingly
        """
        if berv is None:
            berv = self.berv
        if rv is None:
            rv = self.target.rv
        self.w_shifted = hpfspec.spec_help.redshift(self.w,vo=berv,ve=rv)
        self.rv = rv

    def __repr__(self):
        return '<ApVisit, {}>'.format(self.basename)
    

