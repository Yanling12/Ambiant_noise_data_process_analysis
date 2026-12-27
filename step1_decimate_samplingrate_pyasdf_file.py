#!/usr/bin/env python
# coding: utf-8

import pyasdf
from glob import glob
#files =glob('20191028/*.h5') 
files =glob('/media/yanling/bluedisk/userdata/CDSN/*/*/*.h5') 
for i, file in enumerate(files):
    try:    
        ds=pyasdf.ASDFDataSet(file)
        sta_list=ds.waveforms.list()
        for i_, sta in enumerate(sta_list):
            print(sta)
            data=ds.waveforms[sta]
            tags=data.get_waveform_tags()
            print(tags)
            for _i, tag_z in enumerate (tags):
                print(tag_z)
                try:
                    st = ds.waveforms[sta][tag_z]
                    print(st)
                    st.resample(1.0)
                    ds.add_waveforms(st, tag='hhz_11')
                    if tag_z == 'hhz_00' or tag_z == 'bhz_00':
                        del ds.waveforms[sta][tag_z]
                        print(st)
                except:
                    print('no tag')
    except:
        print('cannot open file')



