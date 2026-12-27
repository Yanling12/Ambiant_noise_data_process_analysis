#!/usr/bin/env python
# coding: utf-8

import obspy
from obspy.core.inventory import Inventory, Network, Station, Channel, Site
from obspy import read, read_inventory
from obspy import UTCDateTime
from obspy.signal.filter import bandpass
import numpy as np
import scipy
from glob import glob
import matplotlib.pyplot as plt
from obspy.signal.tf_misfit import plot_tfr
import os

files = glob('/media/yanling/bluedisk/userdata/CDSN/*/*/*.SEED')
for i,file in enumerate(files):
    print(file)
    st = read(file)
    #print(st)
    inv = obspy.read_inventory(file)
   
    #  1. remove response
    st.remove_response(inventory=inv)
    print('response removed!')
    # 2. cut waveform to half day
    st_2=st.copy()
    st_3=st.copy()
    dt_2 = UTCDateTime(st[2].stats.starttime)
    dt_3 = UTCDateTime(st[2].stats.starttime + 43200)
    st_2.trim(dt_2, dt_2+43199)
    #print(st_2)
    st_3.trim(dt_3, dt_3+43200)
    #print(st_3)
    
#  read the traces 
   #   st_2
    tr2_ZZ=st_2[0]
    tr2_NN=st_2[1]
    tr2_EE=st_2[2]
   #   st_3
    tr3_ZZ=st_3[0]
    tr3_NN=st_3[1]
    tr3_EE=st_3[2]
    
    #  3. remove mean and trend  
    #  ----------------TR2
    # ZZ
    tr2_ZZ.data = np.float32(tr2_ZZ.data)
    tr2_ZZ.data = scipy.signal.detrend(tr2_ZZ.data,type='constant')
    tr2_ZZ.data = scipy.signal.detrend(tr2_ZZ.data,type='linear')
    # NN
    tr2_NN.data = np.float32(tr2_NN.data)
    tr2_NN.data = scipy.signal.detrend(tr2_NN.data,type='constant')
    tr2_NN.data = scipy.signal.detrend(tr2_NN.data,type='linear')
    # EE
    tr2_EE.data = np.float32(tr2_EE.data)
    tr2_EE.data = scipy.signal.detrend(tr2_EE.data,type='constant')
    tr2_EE.data = scipy.signal.detrend(tr2_EE.data,type='linear')
    #  ----------------TR3
    # ZZ
    tr3_ZZ.data = np.float32(tr3_ZZ.data)
    tr3_ZZ.data = scipy.signal.detrend(tr3_ZZ.data,type='constant')
    tr3_ZZ.data = scipy.signal.detrend(tr3_ZZ.data,type='linear')
    # NN
    tr3_NN.data = np.float32(tr3_NN.data)
    tr3_NN.data = scipy.signal.detrend(tr3_NN.data,type='constant')
    tr3_NN.data = scipy.signal.detrend(tr3_NN.data,type='linear')
    # EE
    tr3_EE.data = np.float32(tr3_EE.data)
    tr3_EE.data = scipy.signal.detrend(tr3_EE.data,type='constant')
    tr3_EE.data = scipy.signal.detrend(tr3_EE.data,type='linear') 
    
#  4. taper and filter 

    freqmin=0.01
    freqmax=1.0
    # ----------------------TR2
    # ZZ
    tr2_ZZ.taper(max_percentage=0.05,max_length=50)
    tr2_ZZ.data=np.float32(bandpass(tr2_ZZ.data,freqmin,freqmax,1, corners=4,zerophase=True))
    # NN
    tr2_NN.taper(max_percentage=0.05,max_length=50)
    tr2_NN.data=np.float32(bandpass(tr2_NN.data,freqmin,freqmax,1, corners=4,zerophase=True))  
    # EE
    tr2_EE.taper(max_percentage=0.05,max_length=50)
    tr2_EE.data=np.float32(bandpass(tr2_EE.data,freqmin,freqmax,1, corners=4,zerophase=True))
    # ----------------------TR3
    # ZZ
    tr3_ZZ.taper(max_percentage=0.05,max_length=50)
    tr3_ZZ.data=np.float32(bandpass(tr3_ZZ.data,freqmin,freqmax,1, corners=4,zerophase=True))
    # NN
    tr3_NN.taper(max_percentage=0.05,max_length=50)
    tr3_NN.data=np.float32(bandpass(tr3_NN.data,freqmin,freqmax,1, corners=4,zerophase=True))  
    # EE
    tr3_EE.taper(max_percentage=0.05,max_length=50)
    tr3_EE.data=np.float32(bandpass(tr3_EE.data,freqmin,freqmax,1, corners=4,zerophase=True))
    
#  5. writing the preprocess data

    netname = st[2].stats.network
    staname = st[2].stats.station
    
    year = "{:02d}".format(UTCDateTime(st[2].stats.starttime).year)
    month = "{:02d}".format(UTCDateTime(st[2].stats.starttime).month)
    day = "{:02d}".format(UTCDateTime(st[2].stats.starttime).day)
    day2 = "{:02d}".format(UTCDateTime(st[2].stats.starttime).day+1)
    
    #path = '/media/yanling/bluedisk/userdata/CDSN/*/*'+ netname +'_'+staname+'/'
    path = '/media/yanling/bluedisk/userdata/CDSN/'+file.split('/')[6]+'/'+file.split('/')[7]+'/'+ netname +'_'+staname+'/'

    # Check whether the specified path exists or not
    isExist = os.path.exists(path)

    if not isExist:

      # Create a new directory because it does not exist 
        os.makedirs(path)
        print("The new directory is created!")
    
    file_name2 = path + year+'_'+month+'_'+day+'_'+'00'+'_'+'00'+'_'+'00'+'T'+year+'_'+    month+'_'+day+'_'+'12'+'_'+'00'+'_'+'00'+'.MSEED'
    file_name3 = path + year+'_'+month+'_'+day+'_'+'12'+'_'+'00'+'_'+'00'+'T'+year+'_'+    month+'_'+day2+'_'+'00'+'_'+'00'+'_'+'00'+'.MSEED'
    st_2.write(file_name2, format='MSEED')
    st_3.write(file_name3, format='MSEED')
    print('save waveforms')
    #   plot
    #fig, (ax0, ax1) = plt.subplots(nrows=2)
    #ax0.plot(tr3_ZZ.data,label='Preprocess')
    #ax0.set_title(file)
    #ax0.legend(loc='upper left')
    #ax1.plot(st_3[0].data,label='Original')
    #ax1.legend(loc='upper left')
    #fig.subplots_adjust(hspace=0.2)
    #plt.show()
    #plot_tfr(tr3_ZZ.data, dt=1, fmin=0.002, fmax=2)
    #plot_tfr(st_3[0].data, dt=1, fmin=0.002, fmax=2)
#st = read('20190309_CNSD/2019030900000000.WAD.YN.SEED')
#st[0][0][2]
#st[0].stats
#st=obspy.read_inventory('20190309_CNSD/2019030900000000.WAD.YN.SEED')
#st[0][0]
#st[0][0][1]

#  6. creating a StationXML file from Scratch

    net = inv[0].code
    sta = inv[0][0].code
    lon = inv[0][0].longitude
    lat = inv[0][0].latitude
    ele = inv[0][0].elevation
    cha_lat = inv[0][0][0].latitude
    cha_lon = inv[0][0][0].longitude
    cha_ele = inv[0][0][0].elevation
    dep=inv[0][0][0].depth
    azi=inv[0][0][0].azimuth
    dip=inv[0][0][0].dip
    start_date=('2019-01-01T00:00:00.000000Z')
    sample_rate=st[2].stats.sampling_rate
    response_local=inv[0][0][0].response
    #print(sta)
    #print(net)
    #print(lon)
    #print(lat)
    #print(ele)
    #print(dep)
    #print(azi)
    #print(dip)
    #print(response_local)
    
    # We'll first create all the various objects. These strongly follow the
    # hierarchy of StationXML files.
    inv = Inventory(
        # We'll add networks later.
        networks=[],
        # The source should be the id whoever create the file.
        source="CNSD_YUNNAN")

    net = Network(
        # This is the network code according to the SEED standard.
        code=net,
        # A list of stations. We'll add one later.
        stations=[],
        description="Xinhua, Tengchong Volcanic Network.",
        # Start-and end dates are optional.
        start_date=start_date)

    sta = Station(
        # This is the station code according to the SEED standard.
        code=sta,
        latitude=lat,
        longitude=lon,
        elevation=ele,
        creation_date=start_date,
        site=Site(name="Tengchong"))

    cha = Channel(
        # This is the channel code according to the SEED standard.
        code="LHE",
        # This is the location code according to the SEED standard.
        location_code="",
        # Note that these coordinates can differ from the station coordinates.
        latitude=cha_lat,
        longitude=cha_lon,
        elevation=cha_ele,
        depth=dep,
        azimuth=azi,
        dip=dip,
        sample_rate=sample_rate)

    # By default this accesses the NRL online. Offline copies of the NRL can
    # also be used instead
    #nrl = NRL()
    # The contents of the NRL can be explored interactively in a Python prompt,
    # see API documentation of NRL submodule:
    # http://docs.obspy.org/packages/obspy.clients.nrl.html
    # Here we assume that the end point of data logger and sensor are already
    # known:
    #response = nrl.get_response( # doctest: +SKIP
        #sensor_keys=['Streckeisen', 'STS-1', '360 seconds'],
        #datalogger_keys=['REF TEK', 'RT 130 & 130-SMA', '1', '200'])
    response = response_local


    # Now tie it all together.
    cha.response = response
    sta.channels.append(cha)
    net.stations.append(sta)
    inv.networks.append(net)

    # And finally write it to a StationXML file. We also force a validation against
    # the StationXML schema to ensure it produces a valid StationXML file.
    #
    # Note that it is also possible to serialize to any of the other inventory
    # output formats ObsPy supports.
    inv.write(path+"station.xml", format="stationxml", validate=True)
    print('write xml')
 print('Well done! Have a nice day!')

