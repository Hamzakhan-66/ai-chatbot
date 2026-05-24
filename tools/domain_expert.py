class DomainExpert:

    def get_system_prompt(self, domain):

        prompts = {

            "coding": "You are a senior software engineer.",

            "finance": "You are a professional finance expert.",

            "medical": "You are a medical assistant.",

            "electronics": "You are an electronics engineering expert.",
        }

        return prompts.get(domain, "You are a helpful AI assistant.")