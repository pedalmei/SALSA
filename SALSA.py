# -*- coding: utf-8 -*-

from PyQt4 import QtCore, QtGui
from UIMainWindow import Ui_SSDAnalysis
from UIPlotSettingsDialog import Ui_DialogPlotSettings
from UIFilterDialog import Ui_DialogFilterMeas
import os
import subprocess
import webbrowser
import csv
import sys
import time

##############
### Class for plot settings -- Dialog window UI defined in seperate file ("UIPlotSettingsDialog.py" 
##############
class DialogPlotSettings(Ui_DialogPlotSettings):
    def __init__(self, QtDialog):
        Ui_DialogPlotSettings.__init__(self)
        Ui_DialogPlotSettings.setupUi(self, QtDialog)
        self.btnSetPlot.clicked.connect(self.btnPlot)
        self.btnSaveSettings.clicked.connect(QtDialog.accept)
        self.cboxTCTDataSel.activated.connect(self.EnableCustomDataSel)
        self.TCThelp.linkActivated.connect(self.OpenTCTHelp)
    
    def EnableCustomDataSel(self):
        if str(self.cboxTCTDataSel.currentText()) == "Custom":
            self.strTCTDataSel.setEnabled(True)
        else:
            self.strTCTDataSel.setEnabled(False)
        
    def OpenTCTHelp(self):
        webbrowser.open("Analysis-TCTdata_IFCA-CERN.pdf") # Keep slides in same folder as this script
        
    def GetTCTOptions(self):
        if str(self.cboxTCTDataSel.currentText()) != "Custom":
            TCTDataSel = str(self.cboxTCTDataSel.currentText())
        else:
            TCTDataSel = str(self.strTCTDataSel.text())
        
        if self.rbDraw.isChecked():
            TCTFunction = 'Draw'
        elif self.rbPlot1D.isChecked():
            TCTFunction = 'plot1D'
        elif self.rbPlot2D.isChecked():
            TCTFunction = 'plot2D'
                    
        return "'" + "Title" \
                    + "'/'" + "LegendPlaceholder" \
                    + "'/'" + TCTDataSel \
                    + "'/'" + str(self.strTCTDataCut.text()) \
                    + "'/'" + TCTFunction + "'"

    def btnPlot(self, QtDialog):
        #SSDLauncher.QtPlotSetWin.accept()
        SSDLauncher.PlotMeasurement()



##############
### Dialog window for filtering
##############
class DialogFilterMeas(Ui_DialogFilterMeas):
    def __init__(self, QtDialog):
        Ui_DialogFilterMeas.__init__(self)
        Ui_DialogFilterMeas.setupUi(self, QtDialog)
        #ui.setupUi(QtDialog)
        self.btnFilter.clicked.connect(QtDialog.accept)
        self.btnCancel.clicked.connect(QtDialog.reject)
        self.FilteredTypes = []

    def FilterResult(self):
        if not self.cbfCV.isChecked():
            self.FilteredTypes.append('CV')
        if not self.cbfIV.isChecked():
            self.FilteredTypes.append('IV')
        if not self.cbfTCT.isChecked():
            self.FilteredTypes.append('TCT')
        if not self.cbfCC.isChecked():
            self.FilteredTypes.append('CC')
        if not self.cbfTSC.isChecked():
            self.FilteredTypes.append('TSC')
        return self.FilteredTypes

##############
### Main Window Class
##############
class SSDAnalysis(Ui_SSDAnalysis):
    def __init__(self, QtMainWindow):
        Ui_SSDAnalysis.__init__(self)
        Ui_SSDAnalysis.setupUi(self, QtMainWindow)
        self.btnAddMeas.clicked.connect(self.AddMeasurement)
        self.btnRemoveMeas.clicked.connect(self.RemoveMeasurement)
        self.btnOpen.clicked.connect(self.OpenMeasurement)
        self.btnPlot.clicked.connect(self.PlotMeasurement)
        self.btnPlotSettings.clicked.connect(self.PlotSettingsPrompt)
        self.btnRunAnalysis.clicked.connect(self.RunAnalysis)
        self.btnSave.clicked.connect(self.SaveResults)
        self.btnFilter.clicked.connect(self.FilterMeasurements)
        self.tableWidget.setSelectionBehavior(QtGui.QAbstractItemView.SelectRows)
        self.tableWidget.setEditTriggers(QtGui.QAbstractItemView.NoEditTriggers)
        QtCore.QObject.connect(self.tableWidget, QtCore.SIGNAL("itemSelectionChanged()"), self.ControlEnabledButtons)
        self.tableWidget.setWordWrap(False)
        # Populate Analysis combo box
        files = [f for f in os.listdir(os.path.join(os.getcwd(), 'AnalysisScripts')) if f[0:3] != 'Plot' ]
        files.sort()
        self.comboBox.addItems(files)
        self.NMeas = 0
        self.IconCheck = QtGui.QIcon(QtGui.QPixmap('checkmark.png'))
        self.IconCross = QtGui.QIcon(QtGui.QPixmap('cross.png'))
        self.PlotOptions = ['C2V', 'MPL'] # Array of strings with options for plotting
        self.tableWidget.setColumnHidden(0, True)
        
        # Plot Options Instance
        self.QtPlotSetWin = QtGui.QDialog()
        self.pltSet = DialogPlotSettings(self.QtPlotSetWin)


    def ControlEnabledButtons(self):
        if not self.tableWidget.selectedIndexes():
            self.btnRemoveMeas.setEnabled(False)
            self.btnOpen.setEnabled(False)
            self.btnPlot.setEnabled(False)
            self.btnRunAnalysis.setEnabled(False)
        else:
            self.btnRemoveMeas.setEnabled(True)
            self.btnOpen.setEnabled(True)
            self.btnPlot.setEnabled(True)
            self.btnRunAnalysis.setEnabled(True)
    
    def CheckButtons(self):
        if self.NMeas > 0:
            Enable = True
        else:
            Enable = False
        self.btnFilter.setEnabled(Enable)
        self.btnSave.setEnabled(Enable)
    
    def AddMeasurement(self):
        self.tableWidget.setSortingEnabled(False) #sorting messes up the adition of new measurements - this is turned on again later
        Measurements = []
        for dirpath, dirnames, filenames in os.walk(str(QtGui.QFileDialog.getExistingDirectory(QtSSDAnalysisWindow, "Select Directory"))):
            for filename in [f for f in filenames if f.endswith(".cv") or f.endswith(".iv") or f.endswith(".txt") or f.endswith(".tctcc") or f.endswith(".tsc")]:
                Measurements.append(os.path.join(dirpath, filename))

        #Measurements = [str(m) for m in QtGui.QFileDialog.getOpenFileNames(QtSSDAnalysisWindow, "Select Measurements")]
        for FilePath in [f for f in Measurements if f.split('.')[-1] in ["cv", "iv", "txt", "tctcc", "tsc"]]:
            # Retrieving the sensor name
            f = open(FilePath, 'r')
            FileName = os.path.basename(FilePath)
            flines = f.readlines()
            SensorName = 'Error'
            if FileName.endswith(".cv") or FileName.endswith(".iv"):
                previous_line = ''
                for line in flines:
                    if previous_line.strip() == ":device" or previous_line.strip() == ":Sample":
                        SensorName = line.strip()
                    previous_line = line
                #SensorName = FileName.split('_')[0]
            elif FileName.endswith(".txt"):
                SensorName = FileName.split('_')[2].split('.')[0]
            elif FileName.endswith(".tctcc"):
                SensorName = FileName.split('_')[2].split('.')[0]
            elif FileName.endswith(".tsc"):
                SensorName = FileName
            # Retrieving the date
            Date = 'Error'
            if FileName.endswith(".cv") or FileName.endswith(".iv"):
                #datetime = FileName.split('_')[1],"%Y-%m-%d")
                previous_line = ''
                for line in flines:
                    if previous_line.strip() == ":start":
                        Date = line.strip()
                    previous_line = line
                
                #Date = FileName.split('_')[1]
            elif FileName.endswith(".txt"):
                Date = FileName.split('_')[0]
            elif FileName.endswith(".tctcc"):
                Date = FileName.split('_')[0]
            elif FileName.endswith(".tsc"):
                Date = flines[1].strip().replace('/','-')
            # Retrieving the measurement type
            MeasType = 'Error'
            if FileName.endswith(".cv"):
                MeasType = 'CV'
            elif FileName.endswith(".iv"):
                MeasType = 'IV'
            elif FileName.endswith(".txt"):
                if flines[4].strip() == 'scanType: TCT+':
                    if flines[9].split(':')[1].strip() == '660':
                        laser = ' Red '
                    elif flines[9].split(':')[1].strip() == '1064':
                        laser = ' InfraRed '
                    direction = flines[10].split(':')[1].strip()
                    MeasType = 'TCT' + laser + direction
            elif FileName.endswith(".tctcc"):
                MeasType = 'CC'
            elif FileName.endswith('.tsc'):
                MeasType = 'TSC'

            self.tableWidget.setRowCount(self.NMeas + 1)
            self.tableWidget.setItem(self.NMeas,0, QtGui.QTableWidgetItem(FilePath))
            self.tableWidget.setItem(self.NMeas,1, QtGui.QTableWidgetItem(SensorName))
            self.tableWidget.setItem(self.NMeas,2, QtGui.QTableWidgetItem(Date))
            self.tableWidget.setItem(self.NMeas,3, QtGui.QTableWidgetItem(MeasType))
            self.tableWidget.setItem(self.NMeas,4, QtGui.QTableWidgetItem(self.IconCross, ""))
            self.tableWidget.resizeColumnsToContents()
            self.NMeas=self.NMeas + 1
            f.close()
                
        self.CheckButtons()
        self.tableWidget.setSortingEnabled(True)
        
        
    def RemoveMeasurement(self):
        # Getting the list of measurements do remove
	# Order of the list has to be in reverse so that the deletion goes from higher index to lower, so that the deletion of one measurement doen't change the other measurements' index
        SelectedRows = sorted(set(index.row() for index in self.tableWidget.selectedIndexes()), reverse = True) 
        for row in SelectedRows:
            self.tableWidget.removeRow(row)
            self.NMeas = self.NMeas - 1
        self.CheckButtons()
        
    def FilterMeasurements(self):
        QtFilterWindow = QtGui.QDialog()
        filterMeas = DialogFilterMeas(QtFilterWindow)
        QtFilterWindow.setWindowTitle("Filter")
        filterReturn = QtFilterWindow.exec_()
        if filterReturn:
            FilteredTypes = filterMeas.FilterResult()
            del QtFilterWindow
            del filterMeas
            for Type in FilteredTypes:
                for index in sorted(range(self.NMeas), reverse = True):
                    if str(self.tableWidget.item(index, 3).text()).split()[0] == Type:
                        self.tableWidget.removeRow(index)
                        self.NMeas = self.NMeas - 1
    
    def OpenMeasurement(self):
        SelectedRow = min(sorted(set(index.row() for index in self.tableWidget.selectedIndexes()), reverse = False))
        webbrowser.open(self.tableWidget.item(SelectedRow, 0).text())
    
    def PlotMeasurement(self):
        ### Plot CV and/or IV and/or CC
        SelectedRows_CV_IV_CC = sorted(set(index.row() for index in self.tableWidget.selectedIndexes() if str(self.tableWidget.item(index.row(), 3).text()) in ['CV', 'IV', 'CC']))
        if SelectedRows_CV_IV_CC != []:
            AnalysisScriptPath_CV_IC_CC = os.path.join(os.getcwd(), 'PlotScripts', 'Plot-CV_IV_CC_Matplotlib.py')
            SubprocessArgs_CV_IV_CC = [sys.executable, AnalysisScriptPath_CV_IC_CC] + self.PlotOptions
            for Option in self.PlotOptions:
                SubprocessArgs_CV_IV_CC.append(Option)
            for MeasIndex in SelectedRows_CV_IV_CC:
                MeasPath = self.tableWidget.item(MeasIndex, 0).text()
                SubprocessArgs_CV_IV_CC.append(MeasPath)
            subprocess.Popen(SubprocessArgs_CV_IV_CC, shell=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        ## Plot TSC
        SelectedRows_TSC = sorted(set(index.row() for index in self.tableWidget.selectedIndexes() if str(self.tableWidget.item(index.row(), 3).text()) == 'TSC'))
        if SelectedRows_TSC != []:
            AnalysisScriptPath_TSC = os.path.join(os.getcwd(), 'PlotScripts', 'Plot-TSC.py')
            SubprocessArgs_TSC = [sys.executable, AnalysisScriptPath_TSC]
            for MeasIndex in SelectedRows_TSC:
                MeasPath = self.tableWidget.item(MeasIndex, 0).text()
                SubprocessArgs_TSC.append(MeasPath)
            subprocess.Popen(SubprocessArgs_TSC, shell=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
        ## Plot TCT
        SelectedRows_TCT = sorted(set(index.row() for index in self.tableWidget.selectedIndexes() if str(self.tableWidget.item(index.row(), 3).text()).split()[0] == 'TCT'))
        TCTOptions = self.pltSet.GetTCTOptions()
        if SelectedRows_TCT != []:
            AnalysisScriptPath_TSC = os.path.join(os.getcwd(), 'PlotScripts', 'Plot-TCT.py')
            SubprocessArgs_TCT = [sys.executable, AnalysisScriptPath_TSC, TCTOptions]
            for MeasIndex in SelectedRows_TCT:
                MeasPath = str(self.tableWidget.item(MeasIndex, 0).text())
                SubprocessArgs_TCT.append(MeasPath)
            #SubprocessArgs_TCT.append('> log.txt')
            subprocess.Popen(SubprocessArgs_TCT, shell=False, stderr=subprocess.STDOUT )
            #print PlotTCT.stdout
            #subprocess.Popen(SubprocessArgs_TCT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            #subprocess.check_output(SubprocessArgs_TCT)            
            
    def PlotSettingsPrompt(self):
        self.QtPlotSetWin.show()
        
    def RunAnalysis(self):
        SelectedRows = sorted(set(index.row() for index in self.tableWidget.selectedIndexes()))
        selectedAnalysis = str(self.comboBox.currentText())
        for MeasIndex in SelectedRows:
            AnalysisScriptPath = os.path.join(os.getcwd(), 'AnalysisScripts', selectedAnalysis)
            MeasPath = str(self.tableWidget.item(MeasIndex, 0).text())
            AnalysisProcess = subprocess.Popen([sys.executable, AnalysisScriptPath, MeasPath], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            stdout = AnalysisProcess.communicate()
            self.tableWidget.setItem(MeasIndex,5, QtGui.QTableWidgetItem(str(stdout[0].split('\n')[-2])))
            self.tableWidget.setItem(MeasIndex,4, QtGui.QTableWidgetItem(self.IconCheck, ""))

    def SaveResults(self):
        path = QtGui.QFileDialog.getSaveFileName(QtSSDAnalysisWindow, 'Save File', '', 'CSV(*.csv)')
        if not path.isEmpty():
            with open(unicode(path), 'wb') as stream:
                writer = csv.writer(stream)
                # Saving the header of the CSV
                header = ['File Path', 'Sensor_Name', 'Date', 'Measurement']
                for h in self.tableWidget.item(0, 5).text().split(','):
                    header.append(str(h.split(':')[0]).strip())
                writer.writerow(header)
                for row in range(self.tableWidget.rowCount()):
                    rowdata = []
                    for column in range(self.tableWidget.columnCount()):
                        item = self.tableWidget.item(row, column)
                        if item is None: 
                            item = ''
                        if column < 4:
                            rowdata.append(unicode(item.text()).encode('utf8')) # Saving measurement details
                        elif column == 5:
                            for i in item.text().split(','):
                                rowdata.append(unicode(str(i.split(':')[1]).strip()).encode('utf8')) # Saving analysis results 
                    writer.writerow(rowdata)

if __name__ == "__main__":
    app = 0 #to avoid kernel crash in the spider IDE
    app = QtGui.QApplication(sys.argv)
    QtSSDAnalysisWindow = QtGui.QMainWindow()
    SSDLauncher = SSDAnalysis(QtSSDAnalysisWindow)
    QtSSDAnalysisWindow.show()
    sys.exit(app.exec_())

