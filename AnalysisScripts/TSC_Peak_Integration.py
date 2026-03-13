from ROOT import *
import numpy as np
import sys
import os
from array import array
import time
import signal

# Integration Boundaries - change these two parameters to select the start and end of the peak

UppBound = 500
LowBound = 300

# Constants
eps0 = 8.85E-14 # F/cm
eps = 11.9
q0 = 1.60E-19 # Coulomb

# Sensor parameters
A = 6.927424E-02 # cm^2
d = 47e-4 # cm or 47 um

# File Reading
FilePath = str(sys.argv[1])
MeasFile  = open(FilePath, "r")
TimeData = []
CurrentData = []
TemperatureData = []

# checking if the argument used is indeed a file
if os.path.exists(os.path.dirname(FilePath)) and FilePath.endswith(".tsc"):
    lastline = ''
    BeginFlag = False
    InitTime = -1
    for line in MeasFile.readlines():
        # Reading the data
        if line.strip() == "[BEGIN DATA]":
            BeginFlag = True
            continue    
        if BeginFlag and line.strip()[0] != '[':
            if InitTime == -1:
                InitTime = float(line.split(',')[0])
            TimeData.append(float(line.split(',')[0]) - InitTime)
            CurrentData.append(abs(float(line.split(',')[-1])))
            TemperatureData.append(float(line.split(',')[1]))
            
        lastline = line.strip()
else:
    print 'invalid file'

DataInRange = [(i, xdata) for i, xdata in enumerate(TimeData) if xdata>= LowBound and xdata <= UppBound]
TimeInRange = []
CurrentInRange = []
TemperatureInRange = []
for yindex, x in DataInRange:
    TimeInRange.append(x)
    CurrentInRange.append(CurrentData[int(yindex)])
    TemperatureInRange.append(TemperatureData[int(yindex)])
    
npTimeInRange = np.array(TimeInRange)
npCurrentInRange = np.array(CurrentInRange)

### Plotting
MeasFile.seek(0) # Returns the file reading cursor to the begining of the file
Graph = TGraphErrors()
Graph.SetTitle(os.path.basename(FilePath.split('.')[0]))
Graph.SetFillStyle(0)
Graph.SetFillColor(0)
Graph.SetLineColor(4)

# Reading file
i = 0
BeginFlag = False
PreviousTemp = 0
PreviousTime = 0
for line in MeasFile.readlines():
    if line.strip() == "[BEGIN DATA]":
        BeginFlag = True
        TimeFlag = True
        continue
    if line.strip() == "[END DATA]":
        break
    if BeginFlag:
        if TimeFlag == True:
            InitTime = float(line.split(',')[0])
            TimeFlag = False
        Graph.SetPoint(i, float(line.split(',')[0])-InitTime, -float(line.split(',')[-1]))
        i = i + 1

MGraph = TMultiGraph()
MGraph.Add(Graph)
Can = TCanvas('Can')
MGraph.SetTitle(os.path.basename(FilePath) + ";Time [s];Current [A]")

# Add cursors to show selected range

plotBoundY, plotLowBoundX, plotUppBoundX = array( 'd' ), array( 'd' ), array( 'd' )
plotBoundY.append(1e-14)
plotBoundY.append(1e-7)
plotLowBoundX.append(LowBound)
plotLowBoundX.append(LowBound)
plotUppBoundX.append(UppBound)
plotUppBoundX.append(UppBound)

#plotBoundY = [float(1e-14), float(1e-7)]
#plotLowBoundX = [float(LowBound),float(LowBound)]
#plotUppBoundX = [float(UppBound),float(UppBound)]

LowCursor = TGraph(2, plotLowBoundX, plotBoundY)
UppCursor = TGraph(2, plotUppBoundX, plotBoundY)

LowCursor.SetFillStyle(0)
LowCursor.SetFillColor(0)
LowCursor.SetLineColor(633)

UppCursor.SetFillStyle(0)
UppCursor.SetFillColor(0)
UppCursor.SetLineColor(417)


MGraph.Add(LowCursor)
MGraph.Add(UppCursor)

MGraph.Draw('AWL')
Can.SetLogy()
MGraph.GetYaxis().SetRangeUser(1e-14, 1e-7)
#leg = Can.BuildLegend()
Can.Modified()
Can.Update()

while True:
    if gROOT.GetListOfCanvases().FindObject('Can'):
        time.sleep(1)
    else:
        break

PeakCharge = np.trapz(npCurrentInRange, x=npTimeInRange)
Imax = max(CurrentInRange)
Tmax = TemperatureInRange[CurrentInRange.index(Imax)]
DefConcent = 2*PeakCharge/(q0*A*d)

#print enumerate(TimeData)
print 'Peak_Charge: ' + "{0:.5g}".format(PeakCharge) + ', N: ' + "{0:.5g}".format(DefConcent) + ', Imax: ' + str(Imax) + ', Tmax: ' + str(Tmax), ', Low_Bound: ' + str(LowBound) + ', Upp_Bound: ' + str(UppBound)


