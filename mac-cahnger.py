#!/usr/bin/python2

import subprocess
import optparse
import re


def get_args():
    parser = optparse.OptionParser()
    parser.add_option("-i", "--interface", dest="interface", help="Interface to change Mac")
    parser.add_option("-m", "--mac", dest="new_mac", help="new MAC address")
    (options,arguments) = parser.parse_args()
    if not options.interface: # to handle error, did the user fill that option?
        parser.error('[-] please specify an interface, use --help for more info')
    elif not options.new_mac:
        parser.error('[-] please specify a new MAC, use --help for more info')
    return  options


def change_mac(interface, new_mac):
    print('[*] Changing MAC address for ' + interface + ' to ' + new_mac)
    # run command using this module
    subprocess.call(["ifconfig", interface, "down"])
    subprocess.call(["ifconfig", interface, "down", "hw", "ether", new_mac])
    subprocess.call(["ifconfig", interface, "up"])


# designing algoooo
#1# EXE and read ifconfig res

#2# read MAC from the res
def get_curr_mac(interface):
                                # not otions.inter.. cuz its not accessable this scoop
    ifconfig_res = subprocess.check_output(['ifconfig', interface])
    mac_add_search_res = re.search(r"\w\w:\w\w:\w\w:\w\w:\w\w:\w\w", str(ifconfig_res))

    if mac_add_search_res:
        return mac_add_search_res.group(0)  # group 0 cuz we want the first result
    else:
        print('[-] couldnt read MAC address')



options =  get_args()
curr_mac = get_curr_mac(options.interface)
print('Current MAC =  '+str(curr_mac)) # if there is no mac it will return none

change_mac(options.interface, options.new_mac)

curr_mac = get_curr_mac((options.interface))
if curr_mac == options.new_mac:
    print('[+] MAC have changed to  '+ curr_mac)
else:
    print('[-] Mac didnt changed')
