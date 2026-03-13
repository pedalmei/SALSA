import sys
import os
import numpy as np
from ROOT import *
import re #for regex operations

regex = re.compile('[^a-zA-Z]') #regex object to remove all non alphanumeric characters (https://stackoverflow.com/questions/22520932/python-remove-all-non-alphabet-chars-from-string)

MeasList = [f for f in sys.argv[1:] if os.path.isfile(f) and f.endswith(".tsc")]
#OptList = [op for op in sys.argv[1:] if not os.path.isfile(op) and op in Options] # Not tested yet
# Creating a list with the measurement types selected

HeatingRatePlot = False
ExcludeRampDown = True

MGraph = TMultiGraph()
grList = []
Colors = [1,2,3,4,6,7,8,9]
LStyles = [1,2,3,4,5,6,7,8,9]
#Colors = [4, 633, 417, 806]
NColors = len(Colors)
NLStyles = len(LStyles)
j = 0
TimeFlag = False
StartPlotFlag = False

Xoffset = 0
Yratio = 1
for MeasPath in MeasList: 
    MeasFile = open(MeasPath, "r")
    # Creating a ROOT Graph to add the data to
    Graph = TGraphErrors()
    Graph.SetTitle(os.path.basename(MeasPath.split('.')[0]))
    Graph.SetFillStyle(0)
    Graph.SetFillColor(0)
    Graph.SetLineColor(Colors[j%NColors])
    Graph.SetLineStyle(LStyles[(j/NLStyles)%NLStyles])
    Graph.SetLineWidth(2)
     
    j = j + 1
    # Reading file
    i = 0
    lastline = ''
    BeginFlag = False
    PreviousTemp = 0
    PreviousTime = 0
    TimeZero = -1

    if "LED" in MeasPath:
        Xoffset = 0
        Yratio = 0.1256
    else:
        Xoffset = 0
        Yratio = 1
    
    # If ramp down of temperature is excluded, decide from what timestamp to start plotting
    Temps = []
    Times = []
    for line in MeasFile.readlines():
        if regex.sub('',  line).upper() == "BEGINDATA":
            BeginFlag = True
            continue
        if regex.sub('',  line).upper() == "ENDDATA":
            break
        
        if BeginFlag == True:
            Temps.append(float(line.split(',')[-1]))
            Times.append(float(line.split(',')[0]))
    
    RampDownTimeCut = Times[Temps.index(min(Temps))] # time stamp value at wich the temperature is minimum
    print RampDownTimeCut
    
    MeasFile.seek(0) # prepares file to be read again
    BeginFlag = False
    for line in MeasFile.readlines():
        if regex.sub('',  line).upper() == "BEGINDATA":
            BeginFlag = True
            TimeFlag = True
            continue
        if regex.sub('',  line).upper() == "ENDDATA":
            break
        if BeginFlag:
            if TimeFlag == True:
                InitTime = float(line.split(',')[0])
                TimeFlag = False
            
            if HeatingRatePlot:
                if TimeZero != -1:
                    CurrentTime = (float(line.split(',')[0]) - TimeZero)/60
                    CurrentTemp = float(line.split(',')[1])
                    CoilTemp = float(line.split(',')[3])
                    Graph.SetPoint(i, CoilTemp, (CurrentTemp-PreviousTemp)/(CurrentTime-PreviousTime))
                    i = i + 1
                else:
                    TimeZero = float(line.split(',')[0])
                PreviousTemp = float(line.split(',')[1])
                PreviousTime = (float(line.split(',')[0]) - TimeZero)/60
            
            else:
                if TimeZero >= RampDownTimeCut or ExcludeRampDown == False:         
                    Graph.SetPoint(i, float(line.split(',')[-1]), -float(line.split(',')[2]))
                    #Graph.SetPoint(i, float(line.split(',')[1]), -float(line.split(',')[-1]))
                    i = i + 1
                else:
                    TimeZero = float(line.split(',')[0])
                    #Graph.SetPoint(i, float(line.split(',')[0]) - TimeZero, -float(line.split(',')[-1]))
                    #i = i + 1
            
    grList.append(Graph)
    MGraph.Add(Graph)

Can = TCanvas()
MGraph.Draw('AL')
if HeatingRatePlot:
    MGraph.SetTitle(";Temperature [K];Heating Rate [K/min]")
else:
    MGraph.SetTitle(";Temperature [K];Current [A]")
    Can.SetLogy()
    MGraph.GetYaxis().SetRangeUser(1e-14, 1e-9)
    #MGraph.GetYaxis().SetRangeUser(0, 5e-11)
leg = Can.BuildLegend(0.5,0.7,0.9,0.9)
#MGraph.Modified()
#leg.SetFillStyle(0)
raw_input('...')





