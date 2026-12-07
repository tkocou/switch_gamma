## switch_gamma - a program for flipping the desktop gamma between light and regular
## Written by Thomas Kocourek for Linux desktops
import sys
import subprocess

## Set this next line to 'False' if you intend to use the program in a terminal window
GUI_flag = True
# GUI_flag = False


try:
    import easygui
except Exception as e:
    print(e)
    print("Check your distribution for an 'easygui' module. Failed to import 'easygui'.")
    sys.exit()

light_gamma = '1.5'
medium_gamma = "1.3"
regular_gamma = '1.0'

def test_gamma():
    try:
        testing = subprocess.Popen(["xgamma"], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL, text=True)
        return True
    except Exception as e:
        ## if xgamma is not available, trap error & do nothing
        ## if called from terminal window
        print("Error: ",e)
        print("xgamma cannot be found.")
        
        return False

#x = test_gamma()
if test_gamma():
    results = subprocess.run(["xgamma"],capture_output=True, text=True)
    ## 'results' is a subprocess object. Convert to string object and process it.
    tmp = str(results)
    listing = tmp.split(', ')
    tmp = listing[4].split(' ')
    gamma = tmp[2]
    if gamma < medium_gamma: ## check if gamma is set to regular
        if GUI_flag:
            message = "gamma is set to regular gamma. Switching to medium gamma."
            easygui.msgbox(message, title="Action")
        results = subprocess.Popen(["xgamma","-gamma", medium_gamma], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    elif gamma < light_gamma and gamma > regular_gamma: ## check if gamma is set to medium
        if GUI_flag:
            message = "gamma is set to medium gamma. Switching to light gamma."
            easygui.msgbox(message, title="Action")
        results = subprocess.Popen(["xgamma","-gamma", light_gamma], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
    else:
        if GUI_flag:  ## default - set gamma to regular
            message = "gamma is switching to regular gamma."
            easygui.msgbox(message, title="Action")
        results = subprocess.call(["xgamma","-gamma", regular_gamma], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

