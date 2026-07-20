
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QVBoxLayout
import pandas as pd

app=QApplication([])
w=QWidget()
w.setWindowTitle('Energy Demand Dashboard')
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(BASE_DIR, "Data", "engineered_features.csv")

df = pd.read_csv(data_path)
layout=QVBoxLayout()
layout.addWidget(QLabel('Energy Demand Time Feature Builder'))
layout.addWidget(QLabel(f'Total Records: {len(df)}'))
layout.addWidget(QLabel('Features: Lag, Rolling Mean, Weather, Calendar'))
w.setLayout(layout)
w.show()
app.exec_()
