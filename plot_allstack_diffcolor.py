# %%
#import plotting_modules,glob
#sfiles = glob.glob('/home/yanling/Downloads/6C_data_noisepy/STACK_new/6C.GF01/*.h5')
#plotting_modules.plot_all_moveout(sfiles,'Allstack_linear',1/10,1/2,'ZZ',20,300,True,'/home/yanling/Downloads/6C_data_noisepy/STACK_figures')

# %%
"""
# Plot different color of positive amplitudes and negative amplitudes
"""

# %%
import os
import sys
import glob
import obspy
import scipy
import pyasdf
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from scipy.fftpack import next_fast_len
from obspy.signal.filter import bandpass

# open data for read

sfiles = glob.glob('2_all_stack_onebit/*.h5')
#sfiles = glob.glob('STACK/6C_all/*.h5')

dtype='Allstack_linear'
path='ZZ'
freqmin=1/80
freqmax=1/6
dist_inc=1  #distance bins to stack over
disp_lag=800   # lag times for displaying
savefig=True
#sdir='/home/yanling/Downloads/6C_data_noisepy/STACK_figures' 
#diresied directory to save the figure (if not provided, save to default dir)
#if sdir==None:print('no path selected! save figures in the default path')
ds    = pyasdf.ASDFDataSet(sfiles[0],mode='r')
dt    = ds.auxiliary_data[dtype][path].parameters['dt']
maxlag= ds.auxiliary_data[dtype][path].parameters['maxlag']
stack_method = dtype.split('0')[-1]

# lags for display   
if not disp_lag:disp_lag=maxlag
if disp_lag>maxlag:raise ValueError('lag excceds maxlag!')
t = np.arange(-int(disp_lag),int(disp_lag)+dt,step=(int(2*int(disp_lag)/4)))
indx1 = int((maxlag-disp_lag)/dt)
#indx2 = indx1+2*int(disp_lag/dt)+1
indx2 = indx1+2*int(disp_lag/dt)


# cc matrix
nwin = len(sfiles)
data = np.zeros(shape=(nwin,indx2-indx1),dtype=np.float32)
dist = np.zeros(nwin,dtype=np.float32)
ngood= np.zeros(nwin,dtype=np.int16)  

# load cc and parameter matrix
for ii in range(len(sfiles)):
    sfile = sfiles[ii]

    ds = pyasdf.ASDFDataSet(sfile,mode='r')
    try:
            # load data to variables
        dist[ii] = ds.auxiliary_data[dtype][path].parameters['dist']
        ngood[ii]= ds.auxiliary_data[dtype][path].parameters['ngood']
        tdata    = ds.auxiliary_data[dtype][path].data[indx1:indx2]
    except Exception:
        print("continue! cannot read %s "%sfile);continue

    data[ii] = bandpass(tdata,freqmin,freqmax,int(1/dt),corners=3, zerophase=True)
    
# average cc 

ntrace = int(np.round(np.max(dist)+0.51)/dist_inc)
ndata  = np.zeros(shape=(ntrace,indx2-indx1),dtype=np.float32)
ndist  = np.zeros(ntrace,dtype=np.float32)
print(np.shape(ndata))
for td in range(0,ntrace-1):
    tindx = np.where((dist>=td*dist_inc)&(dist<(td+1)*dist_inc))[0]
    if len(tindx):
        #print(td)
        ndata[td] = np.mean(data[tindx],axis=0)
        ndist[td] = (td+0.5)*dist_inc
#print(np.shape(ndata))
    else:
        ndist[td] = (td+0.5)*dist_inc
print(np.shape(ndist))       

# normalize waveforms 
indx  = np.where(ndist>0)[0]
ndata = ndata[indx]
ndist = ndist[indx]
for ii in range(ndata.shape[0]):
    #print(ii,np.max(np.abs(ndata[ii])))
    #if np.max(np.abs(ndata[ii]))>0:
        ndata[ii] /= np.max(np.abs(ndata[ii]))

## Time windows
tratim_s1=ndist/4
tratim_s2=ndist/2 
tratim_envent=ndist/7


# plotting figures
#max_= 0.5*np.max(np.abs(ndata))
#min_ =np.min(np.abs(ndata))
#fig = plt.figure(figsize=(10,12))
fig,ax = plt.subplots(figsize=(12,8))

#     plot slipes
ax.plot(-tratim_s1,ndist,'r',linewidth='0.5')
ax.plot(-tratim_s2,ndist,'g',linewidth='0.5')
ax.plot(tratim_s1,ndist,'r',linewidth='0.5')
ax.plot(tratim_s2,ndist,'g',linewidth='0.5')
ax.plot(tratim_envent,ndist,'k',linewidth='0.5')
ax.plot(-tratim_envent,ndist,'k',linewidth='0.5')
#ax.imshow(ndata,cmap='seismic',extent=[-disp_lag,disp_lag,ndist[-1],ndist[0]],aspect='auto',origin='lower',vmin = -max_,vmax = max_)
#ax.imshow(ndata,cmap='seismic',extent=[-disp_lag,disp_lag,ndist[0],ndist[-1]],aspect='auto',origin='lower')
ax.matshow(ndata,cmap='seismic',extent=[-disp_lag,disp_lag,ndist[0],ndist[-1]],aspect='auto',origin='lower')
max_period=1/freqmin
min_period=1/freqmax
#ax.set_title('%s: %5.3f-%5.2f s'%(stack_method,freqmin,freqmax))
ax.set_title('%s: %2.1d-%2.2d s'%(stack_method,min_period,max_period))
ax.set_xlabel('time [s]')
ax.set_ylabel('distance [km]')
ax.set_xticks(t)
ax.xaxis.set_ticks_position('bottom')
ax.text(600,1200,'2km/s',fontsize=15)
ax.text(300,1200,'4km/s',fontsize=15)
ax.text(100,1200,'7km/s',fontsize=15)

#outfname = sdir+'/moveout_allstack_'+str(stack_method)+'_'+str(dist_inc)+'kmbin.pdf'
#fig.savefig(outfname, format='pdf', dpi=400)
#plt.savefig('Figures/station_select/romove_zero/'+'original_'+str(1/freqmax)+'_'+str(1/freqmin)+'s.pdf')
#plt.savefig('Figures/station_select/romove_zero/'+'original_'+str(1/freqmax)+'_'+str(1/freqmin)+'s.png')
#plt.savefig('Figures_merged_final/stack_onebit/'+str(1/freqmax)+'_'+str(1/freqmin)+'.png')
#plt.show()
#plt.savefig('Figures/'+'10-20s.pdf')


# %%
glob.glob('2_all_stack_onebit/*.h5')


"""
# plot allstack SAC data
"""

# %%
import os
import sys
import glob
import obspy
import scipy
import pyasdf
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from scipy.fftpack import next_fast_len
from obspy.signal.filter import bandpass

# open data for read

sfiles = glob.glob('/home/yanling/Downloads/2.aftan_extratDisper/2_ALL_SAC/*.sac')
#sfiles = glob.glob('STACK/6C_all/*.h5')

dtype='Allstack_linear'
path='ZZ'
freqmin=1/60
freqmax=1/5
dist_inc=1  #distance bins to stack over
disp_lag=800   # lag times for displaying
savefig=True
#sdir='/home/yanling/Downloads/6C_data_noisepy/STACK_figures' 
#diresied directory to save the figure (if not provided, save to default dir)
#if sdir==None:print('no path selected! save figures in the default path')
ds    = pyasdf.ASDFDataSet(sfiles[0],mode='r')
dt    = ds.auxiliary_data[dtype][path].parameters['dt']
maxlag= ds.auxiliary_data[dtype][path].parameters['maxlag']
stack_method = dtype.split('0')[-1]

# lags for display   
if not disp_lag:disp_lag=maxlag
if disp_lag>maxlag:raise ValueError('lag excceds maxlag!')
t = np.arange(-int(disp_lag),int(disp_lag)+dt,step=(int(2*int(disp_lag)/4)))
indx1 = int((maxlag-disp_lag)/dt)
#indx2 = indx1+2*int(disp_lag/dt)+1
indx2 = indx1+2*int(disp_lag/dt)


# cc matrix
nwin = len(sfiles)
data = np.zeros(shape=(nwin,indx2-indx1),dtype=np.float32)
dist = np.zeros(nwin,dtype=np.float32)
ngood= np.zeros(nwin,dtype=np.int16)  

# load cc and parameter matrix
for ii in range(len(sfiles)):
    sfile = sfiles[ii]

    ds = pyasdf.ASDFDataSet(sfile,mode='r')
    try:
            # load data to variables
        dist[ii] = ds.auxiliary_data[dtype][path].parameters['dist']
        ngood[ii]= ds.auxiliary_data[dtype][path].parameters['ngood']
        tdata    = ds.auxiliary_data[dtype][path].data[indx1:indx2]
    except Exception:
        print("continue! cannot read %s "%sfile);continue

    data[ii] = bandpass(tdata,freqmin,freqmax,int(1/dt),corners=3, zerophase=True)
    
# average cc 

ntrace = int(np.round(np.max(dist)+0.51)/dist_inc)
ndata  = np.zeros(shape=(ntrace,indx2-indx1),dtype=np.float32)
ndist  = np.zeros(ntrace,dtype=np.float32)
print(np.shape(ndata))
for td in range(0,ntrace-1):
    tindx = np.where((dist>=td*dist_inc)&(dist<(td+1)*dist_inc))[0]
    if len(tindx):
        #print(td)
        ndata[td] = np.mean(data[tindx],axis=0)
        ndist[td] = (td+0.5)*dist_inc
#print(np.shape(ndata))
    else:
        ndist[td] = (td+0.5)*dist_inc
print(np.shape(ndist))       

# normalize waveforms 
indx  = np.where(ndist>0)[0]
ndata = ndata[indx]
ndist = ndist[indx]
for ii in range(ndata.shape[0]):
    #print(ii,np.max(np.abs(ndata[ii])))
    #if np.max(np.abs(ndata[ii]))>0:
        ndata[ii] /= np.max(np.abs(ndata[ii]))

## Time windows
tratim_s1=ndist/4
tratim_s2=ndist/2 
tratim_envent=ndist/7


# plotting figures
#max_= 0.5*np.max(np.abs(ndata))
#min_ =np.min(np.abs(ndata))
#fig = plt.figure(figsize=(10,12))
fig,ax = plt.subplots(figsize=(12,8))

#     plot slipes
ax.plot(-tratim_s1,ndist,'r',linewidth='0.5')
ax.plot(-tratim_s2,ndist,'g',linewidth='0.5')
ax.plot(tratim_s1,ndist,'r',linewidth='0.5')
ax.plot(tratim_s2,ndist,'g',linewidth='0.5')
ax.plot(tratim_envent,ndist,'k',linewidth='0.5')
ax.plot(-tratim_envent,ndist,'k',linewidth='0.5')
#ax.imshow(ndata,cmap='seismic',extent=[-disp_lag,disp_lag,ndist[-1],ndist[0]],aspect='auto',origin='lower',vmin = -max_,vmax = max_)
#ax.imshow(ndata,cmap='seismic',extent=[-disp_lag,disp_lag,ndist[0],ndist[-1]],aspect='auto',origin='lower')
ax.matshow(ndata,cmap='seismic',extent=[-disp_lag,disp_lag,ndist[0],ndist[-1]],aspect='auto',origin='lower')
max_period=1/freqmin
min_period=1/freqmax
#ax.set_title('%s: %5.3f-%5.2f s'%(stack_method,freqmin,freqmax))
ax.set_title('%s: %2.1d-%2.2d s'%(stack_method,min_period,max_period))
ax.set_xlabel('time [s]')
ax.set_ylabel('distance [km]')
ax.set_xticks(t)
ax.xaxis.set_ticks_position('bottom')
ax.text(600,1200,'2km/s',fontsize=15)
ax.text(300,1200,'4km/s',fontsize=15)
ax.text(100,1200,'7km/s',fontsize=15)

#outfname = sdir+'/moveout_allstack_'+str(stack_method)+'_'+str(dist_inc)+'kmbin.pdf'
#fig.savefig(outfname, format='pdf', dpi=400)
#plt.savefig('Figures/station_select/romove_zero/'+'original_'+str(1/freqmax)+'_'+str(1/freqmin)+'s.pdf')
#plt.savefig('Figures/station_select/romove_zero/'+'original_'+str(1/freqmax)+'_'+str(1/freqmin)+'s.png')
plt.savefig('Figures_merged_final/stack/'+str(1/freqmax)+'_'+str(1/freqmin)+'s.png')
#plt.show()
#plt.savefig('Figures/'+'10-20s.pdf')


# %%
sfiles

# %%
