# Loading the required Libraries
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import argparse




def main():
    
    # Defining the argument parser
    parser = argparse.ArgumentParser(description="Washine Machine")
    parser.add_argument("--dirtiness", type=float, required=True, help="Dirtiness value")
    parser.add_argument("--load", type=float, required=True, help="load")
    arg=parser.parse_args()
    
    # Defining the linguistic libraries
    dirtiness = ctrl.Antecedent(np.arange(0,101,1),"dirtiness")
    load = ctrl.Antecedent(np.arange(0,101,1),"load")
    time = ctrl.Consequent(np.arange(0,61,1),"time")


    # Defining the membership function to linguistic variables
    dirtiness.automf(3, names=["SD","MD","LD"])
    load.automf(3, names=["SL","ML","LL"])
    time.automf(5, names=["VS","S","M","L","VL"])
    
    
    # Formulate the rules
    rule1 = ctrl.Rule(dirtiness['SD'] & load['SL'], time['VS'])
    rule2 = ctrl.Rule(dirtiness['SD'] & load['ML'], time['M'])
    rule3 = ctrl.Rule(dirtiness['SD'] & load['LL'], time['L'])
    rule4 = ctrl.Rule(dirtiness['MD'] & load['SL'], time['S'])
    rule5 = ctrl.Rule(dirtiness['MD'] & load['ML'], time['M'])
    rule6 = ctrl.Rule(dirtiness['MD'] & load['LL'], time['L'])
    rule7 = ctrl.Rule(dirtiness['LD'] & load['SL'], time['M'])
    rule8 = ctrl.Rule(dirtiness['LD'] & load['ML'], time['L'])
    rule9 = ctrl.Rule(dirtiness['LD'] & load['LL'], time['VL'])
    
    # build the system with defined rules
    ctrl_sys=ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9])
    ctrl_stim=ctrl.ControlSystemSimulation(ctrl_sys)
    
    
    ctrl_stim.inputs({"dirtiness":arg.dirtiness, "load":arg.load})
    ctrl_stim.compute()
    
    print("Washing time", ctrl_stim.output["time"])


if __name__ == "__main__":
    main()