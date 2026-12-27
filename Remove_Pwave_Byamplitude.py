# %%
import obspy
from obspy.geodetics.base import gps2dist_azimuth
import numpy as np
import obspy.signal.filter
from glob import glob
import matplotlib.pyplot as plt
import pyasdf


# %%
#read the h5 files
dirh5=('/home/yanling/Downloads/6C_data_noisepy/CCF')
files=glob(dirh5+'/*.h5') 
for _i, file in enumerate(files[0:1]):
    print(file)
    ds=pyasdf.ASDFDataSet(file,mode='a')
    stalist=ds.auxiliary_data.list()
    

# %%
#read the sta_pair waveform in each h5 file
for _i, sta_pair in enumerate(stalist):
    list=ds.auxiliary_data[sta_pair].list()
    # one component
    if len(list)==0:
        print(len(list))
    elif len(list)==1:
        comp=ds.auxiliary_data[sta_pair].list()[0]
        waveform=ds.auxiliary_data[sta_pair][comp].data[:]
        print(waveform)
        dist=ds.auxiliary_data[sta_pair][comp].parameters["dist"]
        print(dist)
        
        traveltime1=dist/4
        traveltime2=dist/2
        time=np.arange(-600,600,0.5)
        # filtering
        waveform_noi=obspy.signal.filter.bandpass(waveform,1/10,1/5,2,corners=3,zerophase=True)
        # Traveltime of 
        id1=int(time.shape[0]/2+traveltime1*2)
        id2=int(time.shape[0]/2+traveltime2*2)
        id_o=int(time.shape[0]/2+10*2)
        id_o_l=int(time.shape[0]/2-10*2)
        # max amplitude
        Max_noi=np.abs(waveform_noi[id1:id2]).max()
        Max_Pwave=np.abs(waveform_noi[id_o_l:id_o]).max()
        #if Max_noi/2 < Max_Pwave:
             #del ds.auxiliary_data[sta_pair][comp]
     # two components   
    else:
        print(len(list))
        comp1=ds.auxiliary_data[sta_pair].list()[0]
        waveform1=ds.auxiliary_data[sta_pair][comp1].data[:]
        print('waveform1')
        
        
        comp2=ds.auxiliary_data[sta_pair].list()[0]
        waveform2=ds.auxiliary_data[sta_pair][comp2].data[:]
        print('waveform2')
        
        dist=ds.auxiliary_data[sta_pair][comp1].parameters["dist"]
        print(dist)
        
        traveltime1=dist/4
        traveltime2=dist/2
        time=np.arange(-600,600,0.5)
        
        waveform_noi1=obspy.signal.filter.bandpass(waveform1,1/10,1/5,2,corners=3,zerophase=True)
        waveform_noi2=obspy.signal.filter.bandpass(waveform2,1/10,1/5,2,corners=3,zerophase=True)
        
        id1=int(time.shape[0]/2+traveltime1*2)
        id2=int(time.shape[0]/2+traveltime2*2)
        id_o=int(time.shape[0]/2+10*2)
        id_o_l=int(time.shape[0]/2-10*2)
        # max amplitude of waveform1
        Max_noi1=np.abs(waveform_noi1[id1:id2]).max()
        Max_Pwave1=np.abs(waveform_noi1[id_o_l:id_o]).max()
        # max amplitude of waveform2
        Max_noi2=np.abs(waveform_noi2[id1:id2]).max()
        Max_Pwave2=np.abs(waveform_noi2[id_o_l:id_o]).max()
        #if Max_noi1/2 < Max_Pwave1:
            #del ds.auxiliary_data[sta_pair][comp1]
            
                
        #if Max_noi2/2 < Max_Pwave2:
            #del ds.auxiliary_data[sta_pair][comp2]
            
        
    
        

# %%
Max_noi1

# %%
time.shape[0]

# %%
ds.auxiliary_data['6C.GF18_GE.NPW']

# %%
st=ds.auxiliary_data['6C.GF18_GE.NPW'].HHZ_BHZ.data

# %%
plt.plot(ds.auxiliary_data['6C.GF18_GE.NPW'].HHZ_BHZ.data)
plt.plot(ds.auxiliary_data['6C.GF18_GE.NPW'].HHZ_HHZ.data)

# %%


# %%


# %%


# %%


# %%
del ds.auxiliary_data[sta_pair][comp]

# %%


# %%


# %%
ds.auxiliary_data

# %%


# %%
#delete auxiliary data

#with pyasdf.ASDFDataSet('/home/yanling/Downloads/6C_data_noisepy/no_response/CCF/2019_07_05_00_00_00T2019_07_05_12_00_00.h5') as ds:
#del ds.auxiliary_data["6C.GF01_6C.GF03"]

# %%
waveform=ds.auxiliary_data["6C.GF12_GE.NPW"].HHZ_HHZ.data[:]

# %%
waveform

# %%
time=np.arange(-600,600,0.5)

# %%
waveform_noi=obspy.signal.filter.bandpass(waveform,1/10,1/5,2,corners=3,zerophase=True)

# %%
plt.plot(time,waveform)

# %%
id1=int(time.shape[0]/2+traveltime1*2)
id2=int(time.shape[0]/2+traveltime2*2)
id_o=int(time.shape[0]/2+10*2)
id_o_l=int(time.shape[0]/2-10*2)

# %%
print(np.abs(waveform_noi[id1:id2]).max())
print(np.abs(waveform_noi[id_o_l:id_o]).max())

# %%
Max_noi=np.abs(waveform_noi[id1:id2]).max()
Max_Pwave=np.abs(waveform_noi[id_o_l:id_o]).max()
if Max_noi/2 < Max_Pwave:
    del ds.auxiliary_data["6C.GF01_6C.GF04"].HH
    

# %%
del ds.auxiliary_data["6C.GF12_GE.NPW"].HHZ_BHZ

# %%
ds.auxiliary_data["6C.GF12_GE.NPW"]

# %%
ds.auxiliary_data["6C.GF12_GE.NPW"].HHZ_BHZ

# %%


# %%
plt.plot(time,waveform_noi,'b')
plt.plot(time[id1:id2],waveform_noi[id1:id2],'r')



# %%


# %%


# %%
time=np.arange(-600,600,0.5)
distance_array=np.array([0,2,4,6,8,10])
traveltime1=distance_array*111/4
traveltime2=distance_array*111/2
#dist,az,baz    =   gps2dist_azimuth(evlat,evlon,stlat,stlon)
#deg=dist/111/1000

# %%
fig=plt.figure(figsize=(10,5))
plt.plot(time,waveform_noi)
#plt.xlim(-400,50)

# %%
fig = plt.figure(figsize=(4,3))

# %%
envelop=obspy.signal.filter.envelope(waveform_noi)

# %%
plt.plot(time,envelop)

# %%
time

# %%
id1=int(time.shape[0]/2+86*2)
id2=int(time.shape[0]/2+172*2)

# %%
time[id1:id2]

# %%
plt.plot(time,waveform_noi,'b')
plt.plot(time[id1:id2],waveform_noi[id1:id2],'r')



# %%
id_o=int(time.shape[0]/2+10*2)
id_o_l=int(time.shape[0]/2-10*2)

# %%
#plt.plot(time,waveform_noi,'b')
plt.plot(time[id1:id2],waveform_noi[id1:id2],'r')
plt.plot(time[id_o_l:id_o],waveform_noi[id_o_l:id_o],'g')

# %%
np.abs(waveform_noi[id1:id2]).max()

# %%
np.abs(waveform_noi[id_o_l:id_o]).max()

# %%
