import warnings
warnings.filterwarnings("ignore", message="No pricing data")

from toyaikit.chat.interface import StdOutputInterface

from fitness_nutrition_assistant.agent import create_agent


class QuietInterface(StdOutputInterface):
    def display_function_call(self, function_name, arguments, result):
        print(f"  [busca] {function_name} {arguments}")


agent = create_agent(QuietInterface())
agent.run()