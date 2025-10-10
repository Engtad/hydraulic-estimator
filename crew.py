from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
import panel as pn
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators



chat_interface = pn.chat.ChatInterface()
from crewai.tasks.task_output import TaskOutput

def print_output(output: TaskOutput):

    message = output.raw
    chat_interface.send(message, user=output.agent, respond=False)




@CrewBase
class Hyd001():
    """hyd001 crew"""
    

   
   
    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def requirements_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['requirements_agent'], # type: ignore[index]
            verbose= True,
            memory= True,
            delegation=False,
            max_iter= 25,
            max_rpm= 60
        )

    @agent
    def concept_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['concept_agent'], # type: ignore[index]
            verbose= True,
            memory= True,
            delegation=False,
            max_iter= 25,
            max_rpm= 60
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def gather_task(self) -> Task:
        return Task(
            config=self.tasks_config['gather_task'], # type: ignore[index]
            callback=print_output    
        )
    

    @task
    def concept_task(self) -> Task:
        return Task(
            config=self.tasks_config['concept_task'], # type: ignore[index]
            output_file='report.md',
            callback=print_output,
            human_input=True,
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the hyd001 crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
