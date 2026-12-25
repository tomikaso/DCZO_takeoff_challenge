import pandas as pd
import ftplib
import constants
import datetime as dt

# Extract the unique sheet ID from your URL
sheet_id = constants.sheet_id  # gets the id of the google sheet;
takeoff_sheet = "takeoffs"
flight_sheet = "flights"

# Reformat the URL to request a CSV export
csv_url_takeoffs = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv&sheet={takeoff_sheet}"
csv_url_flights = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv&sheet={flight_sheet}"

# map setup
zero_lat, zero_long = 47.390626, 8.480846

# Read into a Pandas DataFrame
df_takeoffs = pd.read_csv(csv_url_takeoffs)
df_flights = pd.read_csv(csv_url_flights)

# takeoffs
takeoffs = ''
row = 0
while row < len(df_takeoffs):
    print(df_takeoffs['latitude'][row], df_takeoffs['longitude'][row], df_takeoffs['Startplatz'][row])
    takeoffs += df_takeoffs['Startplatz'][row] + ',' + str(df_takeoffs['latitude'][row]) + \
                ',' + str(df_takeoffs['longitude'][row]) + ','
    row = row + 1
print(takeoffs)

# flights
flights = ''
row = 0
while row < len(df_flights):
    flights += df_flights['Datum'][row] + ',' + str(df_flights['Pilot'][row]) + ',' + df_flights['Startplatz'][row] + \
        ',' + str(df_flights['Höhenmeter'][row]) + ','
    row = row + 1
print(flights)
today = dt.datetime.now()
status = f"Stand: {today.strftime('%d.%m.%Y - %H:%M')} Uhr, {row} Flüge."
print(status)
# save takeoff-file
# path = ''  # test on windows
path = '/home/solarmanager/takeoff_challenge/'  # for Raspi
takeoff_file = open(path + 'takeoffs.txt', 'w')
takeoff_file.write(takeoffs)
flight_file = open(path + 'flights.txt', 'w')
flight_file.write(flights)
status_file = open(path + 'status.txt', 'w')
status_file.write(status)

# make security-Copy
flight_file = open(path + 'flights' + today.strftime("%Y%m%d") + '.txt', 'w')
flight_file.write(flights)
takeoff_file.close()
flight_file.close()
status_file.close()
print("champion ranking created")

# send it to DCZO-webserver
session = ftplib.FTP('ftp.dczo.ch', constants.ftp_user, constants.ftp_pw)
file0 = open(path + 'takeoffs.txt', 'rb')  # file to send
session.storbinary('STOR takeoff_challenge/takeoffs.txt', file0)  # send the file
file0 = open(path + 'flights.txt', 'rb')  # file to send
session.storbinary('STOR takeoff_challenge/flights.txt', file0)  # send the file
file0 = open(path + 'status.txt', 'rb')  # file to send
session.storbinary('STOR takeoff_challenge/status.txt', file0)  # send the file
file0.close()  # close file and FTP
session.quit()
print("files sent to DCZO")
