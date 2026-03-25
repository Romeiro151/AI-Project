import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


def calculate_prob(level_input, effect_input):

    level = ctrl.Antecedent(np.arange(-50, 51, 1), "level")
    effect = ctrl.Antecedent(np.arange(0, 4.1, 0.1), "effect")
    probability = ctrl.Consequent(np.arange(0, 1.01, 0.01), "probability")

    level["baixo"] = fuzz.trimf(level.universe, [-50, -50, -5])
    level["neutro"] = fuzz.trimf(level.universe, [-15, 0, 15])
    level["alto"] = fuzz.trimf(level.universe, [-5, 50, 50])

    effect["ineficaz"] = fuzz.trimf(effect.universe, [0, 0, 1])
    effect["normal"] = fuzz.trimf(effect.universe, [0.5, 1, 2])
    effect["eficaz"] = fuzz.trimf(effect.universe, [1, 2, 4])

    probability["baixa"] = fuzz.trimf(probability.universe, [0, 0, 0.4])
    probability["media"] = fuzz.trimf(probability.universe, [0.3, 0.7, 0.9])
    probability["alta"] = fuzz.trimf(probability.universe, [0.6, 1, 1])

    rule1 = ctrl.Rule(level["alto"] & effect["eficaz"], probability["alta"])
    rule2 = ctrl.Rule(level["neutro"] & effect["normal"], probability["media"])
    rule3 = ctrl.Rule(level["baixo"] & effect["ineficaz"], probability["baixa"])
    rule4 = ctrl.Rule(level["neutro"] & effect["eficaz"], probability["alta"])
    rule5 = ctrl.Rule(level["neutro"] & effect["ineficaz"], probability["baixa"])
    rule6 = ctrl.Rule(level["alto"] & effect["ineficaz"], probability["media"])
    rule7 = ctrl.Rule(level["alto"] & effect["normal"], probability["alta"])
    rule8 = ctrl.Rule(level["baixo"] & effect["eficaz"], probability["media"])

    prob_ctrl = ctrl.ControlSystem(
        [rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8]
    )
    prob_sim = ctrl.ControlSystemSimulation(prob_ctrl)

    prob_sim.input["level"] = np.clip(level_input, -50, 50)
    prob_sim.input["effect"] = np.clip(effect_input, 0, 4)

    prob_sim.compute()

    return prob_sim.output["probability"]
