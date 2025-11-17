#!/usr/bin/env python3
'''
Simple test script to demonstrate agent functionality.
Run this to test a single agent without full setup.

Usage:
    python test_agent_simple.py
'''

import asyncio
import logging
from typing import Dict, List

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s'  # Simple format for demo
)
logger = logging.getLogger(__name__)


# ============================================================================
# Mock Components (for testing without full setup)
# ============================================================================

class MockLLMClient:
    '''Mock LLM client for testing without API keys.'''
    
    async def generate(self, prompt: str) -> str:
        '''Simulate LLM response.'''
        logger.info(f'🤖 LLM prompt: {prompt[:100]}...')
        
        # Simple pattern matching for demo
        if 'create task' in prompt.lower():
            return '''
            Task: Site Preparation
            Duration: 10 days
            Description: Prepare construction site
            '''
        elif 'extract entities' in prompt.lower():
            return '''
            {
                "task_name": "Site Preparation",
                "duration": 10,
                "duration_type": "days"
            }
            '''
        return 'Mock LLM response'


class MockDBSession:
    '''Mock database session for testing.'''
    
    async def execute(self, query):
        logger.debug('📊 Executing query (mock)')
        return None
    
    async def commit(self):
        logger.debug('💾 Committing transaction (mock)')
        pass


# ============================================================================
# Simplified NLP Processor (Working Example)
# ============================================================================

class SimpleNLPProcessor:
    '''
    Simplified NLP Processor for demonstration.
    
    Shows how an agent processes natural language input
    and extracts structured information.
    '''
    
    def __init__(self, llm_client):
        self.llm_client = llm_client
        logger.info('✅ NLP Processor initialized')
    
    async def process_message(self, message: str) -> Dict:
        '''
        🧠 Process user message and extract intent/entities.
        
        Args:
            message: User message text
            
        Returns:
            Dictionary with intent and entities
        '''
        logger.info(f'🧠 Processing message: "{message}"')
        
        # Step 1: Classify intent
        intent = await self.classify_intent(message)
        
        # Step 2: Extract entities
        entities = await self.extract_entities(message)
        
        # Step 3: Build result
        result = {
            'intent': intent,
            'entities': entities,
            'confidence': 0.85,
            'original_message': message
        }
        
        logger.info(f'✅ Intent: {intent["type"]}')
        logger.info(f'✅ Entities found: {len(entities)}')
        
        return result
    
    async def classify_intent(self, message: str) -> Dict:
        '''🎯 Classify the intent of the message.'''
        
        # Simple keyword-based classification (in real app, use LLM)
        message_lower = message.lower()
        
        if 'create' in message_lower and 'project' in message_lower:
            intent_type = 'create_project'
        elif 'create' in message_lower and 'task' in message_lower:
            intent_type = 'create_task'
        elif 'add' in message_lower and 'task' in message_lower:
            intent_type = 'create_task'
        elif 'assign' in message_lower:
            intent_type = 'assign_resource'
        elif 'show' in message_lower or 'what' in message_lower:
            intent_type = 'query'
        else:
            intent_type = 'unknown'
        
        return {
            'type': intent_type,
            'confidence': 0.85
        }
    
    async def extract_entities(self, message: str) -> Dict:
        '''🔍 Extract named entities from message.'''
        
        entities = {}
        
        # Extract task name (simple pattern matching)
        if 'task' in message.lower():
            # Look for quoted text or text after "task"
            words = message.split()
            for i, word in enumerate(words):
                if word.lower() in ['task', 'tasks', 'task:']:
                    if i + 1 < len(words):
                        entities['task_name'] = words[i + 1].strip(':",')
        
        # Extract duration
        for word in message.split():
            if word.isdigit():
                entities['duration'] = int(word)
            if 'day' in word.lower():
                entities['duration_type'] = 'days'
            if 'hour' in word.lower():
                entities['duration_type'] = 'hours'
        
        # Extract project name (look for proper nouns or quoted text)
        if 'project' in message.lower():
            # Simple extraction - in real app, use NER
            import re
            quoted = re.findall(r"'([^']*)'", message)
            if quoted:
                entities['project_name'] = quoted[0]
        
        return entities


# ============================================================================
# Simplified Task Creation Agent (Working Example)
# ============================================================================

class SimpleTaskAgent:
    '''
    Simplified Task Creation Agent for demonstration.
    
    Shows how an agent creates tasks from natural language.
    '''
    
    def __init__(self, db_session, llm_client):
        self.db_session = db_session
        self.llm_client = llm_client
        self.nlp = SimpleNLPProcessor(llm_client)
        logger.info('✅ Task Creation Agent initialized')
    
    async def process(self, input_data: Dict, context: Dict) -> Dict:
        '''
        ✨ Process task creation request from natural language.
        
        Args:
            input_data: Input with message
            context: Conversation context
            
        Returns:
            Result with created task info
        '''
        message = input_data.get('message', '')
        
        logger.info('✨ ***** Starting task creation from NL...')
        
        # Step 1: Process with NLP
        nlp_result = await self.nlp.process_message(message)
        
        # Step 2: Parse task description
        task_data = await self.parse_task_description(message)
        
        # Step 3: Create task (mock)
        task = await self.create_task(task_data, context)
        
        logger.info('✅ ***** Task creation done.')
        
        return {
            'success': True,
            'task': task,
            'nlp_result': nlp_result,
            'message': f'✓ Created task "{task["name"]}" with duration {task["duration"]} {task["duration_type"]}'
        }
    
    async def parse_task_description(self, description: str) -> Dict:
        '''📝 Parse natural language task description.'''
        
        logger.info('📝 Parsing task description...')
        
        # Extract task attributes
        entities = await self.nlp.extract_entities(description)
        
        task_data = {
            'name': entities.get('task_name', 'Unnamed Task'),
            'duration': entities.get('duration', 1),
            'duration_type': entities.get('duration_type', 'days'),
            'description': description
        }
        
        return task_data
    
    async def create_task(self, task_data: Dict, context: Dict) -> Dict:
        '''🆕 Create a task (mock implementation).'''
        
        # In real implementation, this would save to database
        task = {
            'id': 'task-001',
            'name': task_data['name'],
            'duration': task_data['duration'],
            'duration_type': task_data['duration_type'],
            'description': task_data['description'],
            'project_id': context.get('project_id', 'project-001')
        }
        
        logger.info(f'💾 Task created: {task["name"]}')
        
        return task
    
    async def get_capabilities(self) -> List[str]:
        '''Get agent capabilities.'''
        return [
            'Create tasks from natural language',
            'Extract task attributes',
            'Set up dependencies',
        ]


# ============================================================================
# Test Functions
# ============================================================================

async def test_nlp_processor():
    '''Test the NLP Processor.'''
    
    logger.info('=' * 60)
    logger.info('🧪 TEST 1: NLP Processor')
    logger.info('=' * 60)
    
    # Initialize
    llm_client = MockLLMClient()
    nlp = SimpleNLPProcessor(llm_client)
    
    # Test messages
    test_messages = [
        "Create a new task called Site Preparation for 10 days",
        "Add task Foundation Work that takes 20 days",
        "Show me all delayed tasks"
    ]
    
    for i, message in enumerate(test_messages, 1):
        logger.info(f'\n--- Test Message {i} ---')
        result = await nlp.process_message(message)
        logger.info(f'📊 Result: {result}')
    
    logger.info('\n✅ NLP Processor test complete!\n')


async def test_task_agent():
    '''Test the Task Creation Agent.'''
    
    logger.info('=' * 60)
    logger.info('🧪 TEST 2: Task Creation Agent')
    logger.info('=' * 60)
    
    # Initialize
    db_session = MockDBSession()
    llm_client = MockLLMClient()
    agent = SimpleTaskAgent(db_session, llm_client)
    
    # Show capabilities
    capabilities = await agent.get_capabilities()
    logger.info(f'\n🎯 Agent Capabilities:')
    for cap in capabilities:
        logger.info(f'   - {cap}')
    
    # Test task creation
    test_cases = [
        {
            'input': {
                'message': 'Create a task called Site Preparation that takes 10 days'
            },
            'context': {
                'project_id': 'project-123',
                'user_id': 'user-456'
            }
        },
        {
            'input': {
                'message': 'Add task Foundation Work for 20 days'
            },
            'context': {
                'project_id': 'project-123'
            }
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        logger.info(f'\n--- Test Case {i} ---')
        result = await agent.process(test_case['input'], test_case['context'])
        logger.info(f'\n{result["message"]}')
        logger.info(f'📋 Task Details: {result["task"]}')
    
    logger.info('\n✅ Task Agent test complete!\n')


async def interactive_demo():
    '''Interactive demo - chat with the agent!'''
    
    logger.info('=' * 60)
    logger.info('💬 INTERACTIVE DEMO')
    logger.info('=' * 60)
    logger.info('\nYou can now chat with the Task Creation Agent!')
    logger.info('Try commands like:')
    logger.info('  - "Create a task called Testing that takes 5 days"')
    logger.info('  - "Add task Code Review for 2 days"')
    logger.info('  - Type "quit" to exit\n')
    
    # Initialize agent
    db_session = MockDBSession()
    llm_client = MockLLMClient()
    agent = SimpleTaskAgent(db_session, llm_client)
    
    context = {'project_id': 'demo-project', 'user_id': 'demo-user'}
    
    while True:
        try:
            # Get user input
            user_input = input('\n💬 You: ')
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                logger.info('👋 Goodbye!')
                break
            
            if not user_input.strip():
                continue
            
            # Process with agent
            result = await agent.process(
                {'message': user_input},
                context
            )
            
            # Show response
            logger.info(f'\n🤖 Agent: {result["message"]}')
            
        except KeyboardInterrupt:
            logger.info('\n\n👋 Goodbye!')
            break
        except Exception as e:
            logger.error(f'❌ Error: {e}')


# ============================================================================
# Main
# ============================================================================

async def main():
    '''Run all tests.'''
    
    logger.info('\n' + '=' * 60)
    logger.info('🚀 AGENTIC PRIMAVERA EPPM - AGENT TEST SUITE')
    logger.info('=' * 60)
    logger.info('\nThis script demonstrates how agents work without full setup.\n')
    
    # Run tests
    await test_nlp_processor()
    await test_task_agent()
    
    # Interactive demo
    logger.info('=' * 60)
    logger.info('Would you like to try the interactive demo? (y/n)')
    response = input('> ').strip().lower()
    
    if response in ['y', 'yes']:
        await interactive_demo()
    
    logger.info('\n' + '=' * 60)
    logger.info('✅ All tests complete!')
    logger.info('=' * 60)
    logger.info('\n📚 Next Steps:')
    logger.info('  1. Set up database and implement real persistence')
    logger.info('  2. Add OpenAI/Anthropic API integration')
    logger.info('  3. Implement remaining agent methods')
    logger.info('  4. Create API endpoints')
    logger.info('  5. Connect frontend to backend\n')


if __name__ == '__main__':
    asyncio.run(main())

