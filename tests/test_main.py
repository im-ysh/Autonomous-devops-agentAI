from app import main
# import agent_status()
# result = main.agent_status()

def test():
    result = main.agent_status()
    assert result == "Devops agent is SWIFTED"


print(test())