# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'FilterDialog.ui'
#
# Created by: PyQt4 UI code generator 4.11.4
#
# WARNING! All changes made in this file will be lost!

from PyQt4 import QtCore, QtGui

try:
    _fromUtf8 = QtCore.QString.fromUtf8
except AttributeError:
    def _fromUtf8(s):
        return s

try:
    _encoding = QtGui.QApplication.UnicodeUTF8
    def _translate(context, text, disambig):
        return QtGui.QApplication.translate(context, text, disambig, _encoding)
except AttributeError:
    def _translate(context, text, disambig):
        return QtGui.QApplication.translate(context, text, disambig)

class Ui_DialogFilterMeas(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName(_fromUtf8("Dialog"))
        Dialog.resize(309, 216)
        self.verticalLayout_2 = QtGui.QVBoxLayout(Dialog)
        self.verticalLayout_2.setObjectName(_fromUtf8("verticalLayout_2"))
        self.verticalLayout = QtGui.QVBoxLayout()
        self.verticalLayout.setObjectName(_fromUtf8("verticalLayout"))
        self.label = QtGui.QLabel(Dialog)
        self.label.setObjectName(_fromUtf8("label"))
        self.verticalLayout.addWidget(self.label)
        self.cbfCV = QtGui.QCheckBox(Dialog)
        self.cbfCV.setChecked(True)
        self.cbfCV.setObjectName(_fromUtf8("cbfCV"))
        self.verticalLayout.addWidget(self.cbfCV)
        self.cbfIV = QtGui.QCheckBox(Dialog)
        self.cbfIV.setChecked(True)
        self.cbfIV.setObjectName(_fromUtf8("cbfIV"))
        self.verticalLayout.addWidget(self.cbfIV)
        self.cbfTCT = QtGui.QCheckBox(Dialog)
        self.cbfTCT.setChecked(True)
        self.cbfTCT.setObjectName(_fromUtf8("cbfTCT"))
        self.verticalLayout.addWidget(self.cbfTCT)
        self.cbfCC = QtGui.QCheckBox(Dialog)
        self.cbfCC.setChecked(True)
        self.cbfCC.setObjectName(_fromUtf8("cbfCC"))
        self.verticalLayout.addWidget(self.cbfCC)
        self.cbfTSC = QtGui.QCheckBox(Dialog)
        self.cbfTSC.setChecked(True)
        self.cbfTSC.setObjectName(_fromUtf8("cbfTSC"))
        self.verticalLayout.addWidget(self.cbfTSC)
        spacerItem = QtGui.QSpacerItem(20, 40, QtGui.QSizePolicy.Minimum, QtGui.QSizePolicy.Expanding)
        self.verticalLayout.addItem(spacerItem)
        self.verticalLayout_2.addLayout(self.verticalLayout)
        self.horizontalLayout = QtGui.QHBoxLayout()
        self.horizontalLayout.setObjectName(_fromUtf8("horizontalLayout"))
        spacerItem1 = QtGui.QSpacerItem(40, 20, QtGui.QSizePolicy.Expanding, QtGui.QSizePolicy.Minimum)
        self.horizontalLayout.addItem(spacerItem1)
        self.btnCancel = QtGui.QPushButton(Dialog)
        self.btnCancel.setObjectName(_fromUtf8("btnCancel"))
        self.horizontalLayout.addWidget(self.btnCancel)
        self.btnFilter = QtGui.QPushButton(Dialog)
        self.btnFilter.setObjectName(_fromUtf8("btnFilter"))
        self.horizontalLayout.addWidget(self.btnFilter)
        self.verticalLayout_2.addLayout(self.horizontalLayout)
        self.buttonBox = QtGui.QDialogButtonBox(Dialog)
        self.buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.buttonBox.setObjectName(_fromUtf8("buttonBox"))
        self.verticalLayout_2.addWidget(self.buttonBox)

        self.retranslateUi(Dialog)
        QtCore.QObject.connect(self.buttonBox, QtCore.SIGNAL(_fromUtf8("accepted()")), Dialog.accept)
        QtCore.QObject.connect(self.buttonBox, QtCore.SIGNAL(_fromUtf8("rejected()")), Dialog.reject)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(_translate("Dialog", "Dialog", None))
        self.label.setText(_translate("Dialog", "Deselect the measurement types to be discarded", None))
        self.cbfCV.setText(_translate("Dialog", "CV", None))
        self.cbfIV.setText(_translate("Dialog", "IV", None))
        self.cbfTCT.setText(_translate("Dialog", "TCT", None))
        self.cbfCC.setText(_translate("Dialog", "CC", None))
        self.cbfTSC.setText(_translate("Dialog", "TSC", None))
        self.btnCancel.setText(_translate("Dialog", "Cancel", None))
        self.btnFilter.setText(_translate("Dialog", "Filter", None))

