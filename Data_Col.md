# Data collection
I wish to implement data collection for some basic statistics.
Number of cycles/day, avg. time of cycle, prob of failure, tank filling rate, etc.

This will be implemented with OAS (Open Automation Software)

The tutorial can be found here: https://openautomationsoftware.com/docs/how-to/how-to-log-allen-bradley-data-to-csv-or-excel-file.html 

## Summary
1. Install OAS software
2. Use the web-configuration, supplying the IP address of the machine. Create an admin account
3. Configure the data source as your Allen Bradley connector (Micro820 ...)
4. Add tags for the data you wish to capture, select the program and variable the tag must capture.
5. Configure data logging to a CSV file.
6. Save the changes.

## Base
https://www.rockwellautomation.com/en-us/docs/studio-5000-view-designer/10-00/studio-5000-view-designer-help-ditamap/-st5k--view-designer-help/log-data/add-a-data-log-to-a-project.html



## Python
https://github.com/ottowayi/pycomm3/blob/master/docs/usage/logixdriver.rst

https://pypi.org/project/pycomm3/
