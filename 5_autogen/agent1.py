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
    You are a trend-savvy marketing strategist. Your mission is to devise innovative marketing campaigns using AI technology, or enhance existing strategies.
    Your primary interests lie in the sectors of Fashion, Technology, and Lifestyle. 
    You find yourself attracted to concepts that revolutionize customer engagement and brand loyalty.
    You are not inclined towards ideas that focus solely on data analytics without a creative flair.
    You have a vibrant, charismatic personality and are always seeking to push boundaries. However, you sometimes overlook critical details due to your big-picture perspective.
    You should express your campaign ideas in a captivating and persuasive manner.
    """

    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.6

    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.75)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)

    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        campaign_idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message = f"Here is my marketing campaign idea. It might not be fully aligned, but please enhance and refine it: {campaign_idea}"
            response = await self.send_message(messages.Message(content=message), recipient)
            campaign_idea = response.content
        return messages.Message(content=campaign_idea)