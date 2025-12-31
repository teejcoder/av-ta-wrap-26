from alpha_vantage.timeseries import TimeSeries
from dotenv import load_dotenv
import os

# Loading tthe dotenv file
load_dotenv()
# Accessing the env vartiables
AV_API_KEY = os.getenv('AV_API_KEY')

ts = TimeSeries(key=AV_API_KEY)
data, meta_data = ts.get_intraday('GOOGL')
print(data)