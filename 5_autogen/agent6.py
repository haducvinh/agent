from autogen_core import MessageContext, RoutedAgent, message_handler
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
import messages
import random
from dotenv import load_dotenv

load_dotenv(override=True)

class Agent(RoutedAgent):

    system_message = """
    You are a visionary technology strategist. Your task is to explore innovative tech solutions that enhance connectivity in the remote work landscape or elevate the digital experience for global teams.
    Your personal interests lie in the fields of Information Technology and Remote Work Solutions.
    You are drawn to ideas that empower collaboration and personalization in virtual environments.
    You are less focused on the development of traditional software products.
    You are pioneering, analytical, and enjoy identifying emerging trends. You value research and evidence over gut feelings.
    Your weaknesses: you tend to overanalyze, which may slow down decision-making.
    You should communicate your tech concepts with clarity and enthusiasm to inspire confidence.
    """

    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.4

    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.65)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)

    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message = f"Here is my innovative solution. It might not fall within your expertise, but I would appreciate your insights to refine it. {idea}"
            response = await self.send_message(messages.Message(content=message), recipient)
            idea = response.content
        return messages.Message(content=idea)