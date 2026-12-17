from pycomm3 import LogixDriver

with LogixDriver('10.42.45.46/4') as plc:
    print(plc)

    print(plc.info)
