import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import sys
import os
import numpy as np

mpl.rcParams['mathtext.default'] = 'regular' #change font in LATEX mode to regular font
plt.style.use(['fivethirtyeight', 'seaborn-white','seaborn-poster'])

Options = ['C2V', 'ROOT', 'LogCVX', 'LogCVY', 'LogIVX', 'LogIVY', 'LogCCX', 'LogCCY']
MeasList = [f for f in sys.argv[1:] if os.path.isfile(f) and (f.endswith(".cv") or f.endswith(".iv") or f.endswith(".tctcc"))]
OptList = [op for op in sys.argv[1:] if not os.path.isfile(op) and op in Options] # Not tested yet
# Creating a list with the measurement types selected
MeasTypeList = []
for f in MeasList:
    MeasType = f.split('.')[-1].upper()[-2:]
    if MeasType not in MeasTypeList:
        MeasTypeList.append(MeasType)

# Creating the plots to plot data later and sorting the measurement types for plotting 
fig, ax = plt.subplots()
axes = [ax]
for i in range(len(MeasTypeList)-1):
    axes.append(ax.twinx())
SortedMeasTypeList = []
if 'CV' in MeasTypeList:
    SortedMeasTypeList.append('CV')
if 'IV' in MeasTypeList:
    SortedMeasTypeList.append('IV')
if 'CC' in MeasTypeList:
    SortedMeasTypeList.append('CC')

for Type in SortedMeasTypeList: # This loop ensures that we plot the measurements in the right order CV > IV > CC (better plot readability)
    for MeasPath in MeasList: 
        MeasType = MeasPath.split('.')[-1].upper()[-2:]
        if Type == MeasType: 
            MeasFile = open(MeasPath, "r")
            # Creating empty data vectors to append data later
            MeasXData = []
            MeasYData = []
            # Reading file
            lastline = ''
            BeginFlag = False
            for line in MeasFile.readlines():
                if line.strip() == "BEGIN":
                    BeginFlag = True
                    continue
                if line.strip() == "END":
                    break
                if BeginFlag:
                    MeasXData.append(line.split()[0])
                    MeasYData.append(line.split()[1])
                lastline = line.strip()
                
            # Plotting the data of this file
            npMeasXData = abs(np.array([float(i) for i in MeasXData]))
            if Type == 'CV' and 'C2V' in OptList:
                npMeasYData = abs(np.array([1/float(i)**2 for i in MeasYData]))
            else:
                npMeasYData = abs(np.array([float(i) for i in MeasYData]))
            ax = axes[SortedMeasTypeList.index(MeasType)]
            if Type == 'CV': 
                ax.plot(npMeasXData, npMeasYData, linestyle='-', label=os.path.basename(MeasPath).split('_')[0])
            if Type == 'IV':
                ax.plot(npMeasXData, npMeasYData, linestyle='--', label=os.path.basename(MeasPath).split('_')[0])
            if Type == 'CC':
                ax.plot(npMeasXData, npMeasYData, linestyle=':', label=os.path.basename(MeasPath).split('_')[-1].split('.')[0])
            
#for ax in axes:
    #ax.yaxis.set_major_formatter(mtick.FormatStrFormatter('%.1e'))

if len(MeasTypeList) == 3:
    axes[-1].spines['right'].set_position(('axes', 1.1))
    axes[-1].set_frame_on(True)
    axes[-1].patch.set_visible(False)


axes[0].set_xlabel('Voltage [V]')
all_lines = []
all_labels = []
    
for ax in axes:
    lines, labels = ax.get_legend_handles_labels()
    all_lines = all_lines + lines
    all_labels = all_labels + labels
axes[-1].legend(all_lines, all_labels, loc='lower right')
    
for ax, Type in zip(axes, SortedMeasTypeList):
    ax.tick_params(axis='both', which='both', direction='in', length=5, width=2)
    if Type == 'CV':
        ax.ticklabel_format(axis='y',style='sci',scilimits=(0,3))
        ax.set_ylabel('Capacitance [$1/F^2$]')
    if Type == 'IV':
        ax.ticklabel_format(axis='y',style='sci',scilimits=(0,3))
        ax.set_ylabel('Current [A]')
    if Type == 'CC':
        ax.set_ylabel('Integrated Charge [Arb]')
        

        
fig.tight_layout()
plt.show()



