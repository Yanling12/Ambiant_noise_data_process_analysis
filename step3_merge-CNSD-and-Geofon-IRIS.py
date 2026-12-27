#!/usr/bin/env python
# coding: utf-8

import obspy
import pyasdf
import glob
from obspy import read

paths = glob.glob('/media/yanling/bluedisk/userdata/CDSN/*/*/')
for i, path in enumerate(paths):
    print(path)
    asdffiles = glob.glob(path + '*.h5')
    #print(asdffiles)
    staxmlfiles = glob.glob(path + '*/*.xml')
    #print(staxmlfiles)
    #mseedfiles = glob.glob(path + '*/*.MSEED')
    #print(mseedfiles)
    for i_,asdffile in enumerate(asdffiles):
        data = pyasdf.ASDFDataSet(asdffile)
        # add stationxml
        for _i, staxml in enumerate(staxmlfiles):
            data.add_stationxml(staxml)
            #print(asdffile)
        # add waveforms
            mseedfiles = glob.glob(path + staxml.split('/')[8] + '/*.MSEED')
            for j, smeed in enumerate(mseedfiles):
                asdfdate = asdffile.split('/')[8].split('.')[0]
                smeeddate = smeed.split('/')[9].split('.')[0]
                print(smeed)
                if smeeddate == asdfdate:
                    #print('true')            
                    st = read(smeed)
                    print(st[2])
                    data.add_waveforms(st[2],tag='lhz_11')
print('Well done! Have a nice day!')

