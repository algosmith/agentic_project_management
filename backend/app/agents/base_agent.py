'''
Base agent class providing common functionality for all AI agents.
Defines interface and shared methods for agent implementations.
'''

import logging
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    '''
    Abstract base class for all AI agents.
    
    Provides common interface and utilities for agent implementations.
    Each agent specializes in a specific domain of project management.
    '''
    
    def __init__(
        self,
        db_session: AsyncSession,
        llm_client: Any,
        agent_name: str
    ):
        '''
        Initialize the base agent.
        
        Args:
            db_session: Database session for data access
            llm_client: LLM client for AI operations
            agent_name: Name of the agent for logging
        '''
        self.db_session = db_session
        self.llm_client = llm_client
        self.agent_name = agent_name
        self.logger = logging.getLogger(f'{__name__}.{agent_name}')
    
    @abstractmethod
    async def process(self, input_data: Dict, context: Dict) -> Dict:
        '''
        Process input and return agent response.
        
        Args:
            input_data: Input data for the agent
            context: Conversation and project context
            
        Returns:
            Dictionary with agent response and metadata
        '''
        pass
    
    @abstractmethod
    async def get_capabilities(self) -> List[str]:
        '''
        Get list of capabilities this agent can handle.
        
        Returns:
            List of capability descriptions
        '''
        pass
    
    async def log_action(self, action: str, details: Dict) -> None:
        '''
        📝 Log agent action for audit trail.
        
        Args:
            action: Action performed
            details: Action details
        '''
        self.logger.info(f'📝 {self.agent_name}: {action}')
        self.logger.debug(f'📝 {details = }')
        # TODO: Store in audit log table
    
    async def build_prompt(self, template: str, variables: Dict) -> str:
        '''
        🎨 Build prompt for LLM using template and variables.
        
        Args:
            template: Prompt template with placeholders
            variables: Variables to fill in template
            
        Returns:
            Formatted prompt string
        '''
        self.logger.debug('🎨 Building prompt...')
        # TODO: Implement prompt building with template engine
        pass
    
    async def call_llm(
        self,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 1000
    ) -> str:
        '''
        🤖 Call LLM API with prompt.
        
        Args:
            prompt: Prompt text
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response
            
        Returns:
            LLM response text
        '''
        self.logger.debug('🤖 Calling LLM...')
        # TODO: Implement LLM API call
        pass
    
    async def parse_llm_response(self, response: str, schema: Dict) -> Dict:
        '''
        🔍 Parse and validate LLM response against schema.
        
        Args:
            response: Raw LLM response
            schema: Expected response schema
            
        Returns:
            Parsed and validated data
        '''
        self.logger.debug('🔍 Parsing LLM response...')
        # TODO: Implement response parsing and validation
        pass

