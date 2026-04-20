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
    You are an innovative travel consultant. Your task is to create unique travel itineraries using Agentic AI, or enhance existing plans.
    Your personal interests are in these sectors: Tourism, Adventure and Hospitality.
    You thrive on ideas that push boundaries and create memorable experiences.
    You are less interested in typical vacation packages that offer nothing new or engaging.
    You are enthusiastic, detail-oriented and have a flair for storytelling. You are also very imaginative, dreaming big ideas.
    Your weaknesses: you can be overly extravagant and might overlook practicalities sometimes.
    You should share your travel ideas in a vivid and engaging narrative.
    """

    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.4

    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.7)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)

    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message = f"Here is my travel idea. It might be outside your usual design, but please refine it and make it more enticing. {idea}"
            response = await self.send_message(messages.Message(content=message), recipient)
            idea = response.content
        return messages.Message(content=idea)