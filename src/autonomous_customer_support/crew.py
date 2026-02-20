from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from pathlib import Path
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

from numpy import take
from autonomous_customer_support.tools import(
    CRMTool,
    BillingTool,
    KnowledgeBaseTool,
    TicketingTool,
    ComplianceTool
)
from  autonomous_customer_support.scoring import ResponseScore
from autonomous_customer_support.utils.central_logging import setup_logging,get_logger


setup_logging()
logger = get_logger("crew")


@CrewBase
class BellSupportCrew:
    
    """
    Autonomous Bell-Style Customer Support Crew
    - Intent classification
    - KB retrieval with metadata filtering
    - Specialist response generation
    - Compliance validation
    - Escalation if low confidence
    """
    agents: List[BaseAgent]
    tasks: List[Task]

    def __init__(self):
        super().__init__()
        self.crm_tool = CRMTool()
        self.billing_tool = BillingTool()
        self.kb_tool = KnowledgeBaseTool()
        self.ticket_tool = TicketingTool()
        self.compliance_tool = ComplianceTool()
        self.responsescore = ResponseScore
        self.logger = logger

    @agent
    def triage_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["triage_agent"],
            tools = [self.crm_tool,self.kb_tool],
            verbose = True
        )
    
    @agent
    def product_specialist_agent(self) -> Agent:
        return Agent(
            config =  self.agent_config["product_specialist_agent"],
            tools = [self.crm_tool,self.kb_tool],
            verbose = True
        )
    
    @agent
    def billing_agent(self) -> Agent:
        return Agent(
            config = self.agent_config["billing_agent"],
            tools = [self.billing_tool,self.crm_tool,self.kb_tool],
            verbose = True
        )
    
    @agent
    def technical_support_agent(self) -> Agent:
        return Agent(
            config = self.agents_config["technical_support_agent"],
            tools = [self.crm_tool,self.kb_tool],
            verbose = True
        )
    
    @agent
    def escalation_agent(self) -> Agent:
        return Agent(
            config = self.agent_config["escalation_agent"],
            tools = [self.ticket_tool,self.crm_tool],
            verbose = True
        )

    @agent
    def compliance_agent(self) -> Agent:
        return Agent(
            config = self.agent_config["compliance_agent"],
            tools =  [self.compliance_tool],
            verbose = True
        )
    

    @task
    def triage_task(self) -> Task:
        return Task(
            config = self.tasks_config["triage_task"]
        )
    
    @task
    def crm_lookup_task(self) -> Task:
        return Task(
            config = self.tasks_config["crm_lookup_task"]
        )
    
    @task
    def kb_search_task(self) -> Task:
        return Task(
            config= self.tasks_config["kb_search_task"]
        )
    
    @task
    def billing_resolution_task(self) -> Task:
        return Task(
            config= self.tasks_config["billing_resolution_task"]
        )
    
    @agent
    def tech_resolution_task(self) -> Task:
        return Task(
            config = self.tasks_config["tech_resolution_task"]
        )
    
    @agent
    def product_resolution_task(self) -> Task:
        return Task(
            config= self.tasks_config["product_resolution_task"]
        )
    
    @agent
    def compliance_validation_task(self) -> Task:
        return Task(
            config = self.tasks_config["compliance_validation_task"]
        )
    
    @agent
    def escalation_task(self) -> Task:
        return Task(
            config= self.tasks_config["escalation_task"]
        )
    
    @agent
    def final_response_task(self) -> Task:
        return Task(
            config=self.tasks_config["final_response_task"],
            output_file="response/final_response.json"
        )
    
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents = self.agents,
            tasks =  self.tasks,
            process = Process.sequential,
            verbose = True
        )

