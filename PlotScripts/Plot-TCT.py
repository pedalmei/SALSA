import sys
import os
import argparse
import numpy as np
import ROOT
import subprocess

#ROOT.gStyle.SetCanvasPreferGL(True)

MeasList = [f for f in sys.argv[2:] if os.path.isfile(f) and f.endswith(".txt")]
OptList = [op.replace('"', '').replace("'", '') for op in sys.argv[1].split("'/'")]
PlotTitle = OptList[0]
PlotLegend = OptList[1]
DataSelec = OptList[2]
DataCut = OptList[3]
Function = OptList[4]

Rfiles = []
Can = ROOT.TCanvas()
print ''
print "################################## New Plot ##################################"
print ''

if Function == 'Draw':
    Can = ROOT.TCanvas()
    MGraph = ROOT.TMultiGraph()
    for i,MeasPath in enumerate(MeasList): 
        print 'Analyzing ' + MeasPath
        if not os.path.isfile(MeasPath + '.root'):
            #print 'running edge_tree on ' + MeasPath
            subprocess.call(['edge_tree', MeasPath])
        
        f = ROOT.TFile.Open(MeasPath + '.root')
        Rfiles.append(f.Get("edge"))

        n = Rfiles[i].Draw(DataSelec, DataCut, "goff")
        graph = ROOT.TGraph(n, Rfiles[i].GetV2(), Rfiles[i].GetV1())
        MGraph.Add(graph)
    
    MGraph.Draw('apl')    
    Can.Update()
    
elif Function == 'plot1D':
    ROOT.gROOT.ProcessLine(".x ~/LoadEdge.C")
    
    for i,MeasPath in enumerate(MeasList):
        if not os.path.isfile(MeasPath + '.root'):
                #print 'running edge_tree on ' + MeasPath
                subprocess.call(['edge_tree', MeasPath])
    
        #print 'Analyzing ' + MeasPath
        Can = ROOT.TCanvas()
        ROOT.gROOT.ProcessLine("plot1D(" + DataSelec + ", " + DataCut + ", 1, " + os.path.basename(MeasPath) + ")" )
        
     
        
#elif Function == 'plot2D':



#Can.Update()
#rt.gROOT.FindObject('htemp').SetTitle(PlotTitle) 
#htemp.SetTitle(PlotTitle)  
#b = ROOT.TBrowser()
raw_input('...')



