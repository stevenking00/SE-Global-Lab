import json
import os


class ConfigLoader:
    def __init__(self, path):
        # Resolve project root safely (SE-Global-Lab/)
        base_dir = os.path.dirname(os.path.dirname(__file__))
        full_path = os.path.join(base_dir, path)

        with open(full_path, "r") as f:
            self.config = json.load(f)


class InputRouter:
    def __init__(self, rules):
        self.rules = rules

    def route(self, text):
        t = text.lower()

        for key, category in self.rules.items():
            if key in t:
                return category

        return "default"


class IntentEngine:
    def __init__(self, intent_map):
        self.intent_map = intent_map

    def interpret(self, category):
        return self.intent_map.get(category, self.intent_map["default"])


class ExecutionMap:
    def __init__(self, exec_map):
        self.exec_map = exec_map

    def execute(self, intent):
        return self.exec_map.get(intent, "NOOP")


class OutputFormatter:
    def format(self, intent, output):
        return f"[{intent}]::{output}"


class CoreEngine:
    """
    Config-driven Language OS Kernel
    """

    def __init__(self):
        config = ConfigLoader("config/rules.json").config

        self.router = InputRouter(config["routing_rules"])
        self.intent = IntentEngine(config["intent_map"])
        self.executor = ExecutionMap(config["execution_map"])
        self.formatter = OutputFormatter()

    def run(self, text):
        category = self.router.route(text)
        intent = self.intent.interpret(category)
        output = self.executor.execute(intent)

        return self.formatter.format(intent, output)


if __name__ == "__main__":
    engine = CoreEngine()

    print("=== ENGINE START ===")
    print(engine.run("build system"))
    print(engine.run("what is system"))
    print(engine.run("run task"))
    print(engine.run("system override"))
    print("=== ENGINE END ===")
print("FILE LOADED")