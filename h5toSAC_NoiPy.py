# %%
import obspy
from obspy import read
from obspy.io.sac import SACTrace
import pyasdf
from glob import glob
import os


dir_h5=('/home/yanling/Downloads/1.Data_noisepy/2_all_stack_onebit')
files=glob(dir_h5+'/*.h5') 
#files=glob(dirh5)
for _i, file in enumerate(files): 
    print(file)
    
    Asdf=pyasdf.ASDFDataSet(file,mode='r')

    network=file.split('/')[6].split('_')[0].split('.')[0] + '-'+\
    file.split('/')[6].split('_')[1].split('.')[0]
    station_title = file.split('/')[6].split('_')[0].split('.')[1]+\
    '-'+file.split('/')[6].split('_')[1].split('.')[1]
    station_stats = file.split('/')[6].split('_')[0].split('.')[1]+\
    file.split('/')[6].split('_')[1].split('.')[1]
    
    ## averaging the positive and negative signal   
    
    data_ZZ=Asdf.auxiliary_data['Allstack_linear'].ZZ
    ds=data_ZZ.data[:]
    ds2=ds.copy()[::-1]
    ds_new=(ds+ds2)/2
    #waveform=ds_new.auxiliary_data.Allstack_linear.ZZ.data[:]
    
    path='/home/yanling/Downloads/2.aftan_extratDisper/2_ALL_SAC/'
    if not os.path.exists('/home/yanling/Downloads/2.aftan_extratDisper/2_ALL_SAC/'):
         os.mkdir('/home/yanling/Downloads/2.aftan_extratDisper/2_ALL_SAC/')
    #st.write(path+trace.stats.network+'.'+station_title+'.sac',format='SAC')
    #stream = obspy.read(path+trace.stats.network +'.'+ station_title +'.sac')
    
    ##   write the information to SAC
    header = {'b': -800, 'e': 800,'knetwk':network, 'kstnm': station_stats, \
              'stla': data_ZZ.parameters['latS'],\
              'stlo': data_ZZ.parameters['lonS'], 'evla': data_ZZ.parameters['latR'], \
              'evlo': data_ZZ.parameters['lonR'], 'delta': 1,\
             'dist':data_ZZ.parameters['dist']}
    sac = SACTrace(data=ds_new, **header)
    sac.write(path+network +'.'+ station_title +'.sac')
print('done, have a nice day!')
    
    


