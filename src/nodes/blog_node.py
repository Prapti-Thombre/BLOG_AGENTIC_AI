



from langchain_core.messages import SystemMessage, HumanMessage
from src.states.blogstate import BlogState
from src.states.blogstate import Blog


class BlogNode:
    """
    A class to represent the bolg node """

    def __init__(self,llm):
        self.llm=llm


    def title_creation(self,state:BlogState):
        """
        create the title for the blog
        """

        if "topic" in state and state["topic"]:
            prompt = """
You are an expert blog content writer, Use Mark down formatting. Generate blog title for the  {topic}. This title should be creative and SEO friendly"""

            system_message=prompt.format(topic=state["topic"])
            response=self.llm.invoke(system_message)
            return {"blog":{"title":response.content}}


    def content_generation(self,state:BlogState):
        if "topic" in state and state["topic"]:
            system_prompt = """You are expert blog writer. USe MArkdown formatting..
            Generate a detailled blog content with detailed breakdown for the {topic}"""
            system_message = system_prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)
            return {"blog": {"title" : state['blog']['title'], "content": response.content}} 
    def translation(self, state: BlogState):
        """
        Translate the blog title and content
        into the specified language.
        """

        language = state["current_language"]
        blog_title = state["blog"]["title"]
        blog_content = state["blog"]["content"]

        title_prompt = f"""
        Translate the following blog title into {language}.
        Return only the translated title.

        TITLE:
        {blog_title}
        """

        content_prompt = f"""
        Translate the following blog content into {language}.

        - Maintain the original tone and style.
        - Preserve Markdown formatting.
        - Preserve all sections and headings.
        - Do not summarize or omit content.
        - Return only the translated content.

        ORIGINAL CONTENT:
        {blog_content}
        """

        translated_title = self.llm.invoke(title_prompt)
        translated_content = self.llm.invoke(content_prompt)

        return {
            "blog": {
                "title": translated_title.content,
                "content": translated_content.content
            }
        }

    def route(self, state:BlogState):
        return {"current_language": state['current_language']}

    def route_decision(self, state:BlogState):
        """
        Route the content to the respective translation funtion."""

        if state["current_language"] == "hindi":
            return "hindi"
        elif state["current_language"] == "french":
            return "french"
        else:
            return state['current_language']