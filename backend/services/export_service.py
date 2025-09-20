import os
import zipfile
import tempfile
import shutil
from typing import Dict, Any
from datetime import datetime

class ExportService:
    def __init__(self):
        self.temp_dir = tempfile.gettempdir()
    
    async def create_zip(self, agent_data: Dict[str, Any], integration_data: Dict[str, Any]) -> str:
        """Create a ZIP file containing the generated agent"""
        
        # Create temporary directory for the agent
        timestamp = int(datetime.now().timestamp())
        platform = integration_data["config"]["platform"]
        agent_name = f"{platform}_agent_{timestamp}"
        
        temp_agent_dir = os.path.join(self.temp_dir, agent_name)
        os.makedirs(temp_agent_dir, exist_ok=True)
        
        try:
            # Write all files to temporary directory
            for file_path, content in agent_data["files"].items():
                full_path = os.path.join(temp_agent_dir, file_path)
                
                # Create subdirectories if needed
                os.makedirs(os.path.dirname(full_path), exist_ok=True)
                
                # Write file content
                with open(full_path, 'w', encoding='utf-8') as f:
                    f.write(content)
            
            # Create ZIP file
            zip_path = os.path.join(self.temp_dir, f"{agent_name}.zip")
            
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for root, dirs, files in os.walk(temp_agent_dir):
                    for file in files:
                        file_path = os.path.join(root, file)
                        archive_name = os.path.relpath(file_path, temp_agent_dir)
                        zipf.write(file_path, archive_name)
            
            # Clean up temporary directory
            shutil.rmtree(temp_agent_dir)
            
            return zip_path
            
        except Exception as e:
            # Clean up on error
            if os.path.exists(temp_agent_dir):
                shutil.rmtree(temp_agent_dir)
            raise e
    
    async def create_docker_package(self, agent_data: Dict[str, Any], integration_data: Dict[str, Any]) -> str:
        """Create a Docker package for the agent"""
        # Implementation for Docker packaging
        # This would create a Docker image or docker-compose setup
        pass
    
    async def create_github_repo(self, agent_data: Dict[str, Any], integration_data: Dict[str, Any], repo_config: Dict[str, Any]) -> str:
        """Create a GitHub repository with the agent code"""
        # Implementation for GitHub integration
        # This would use GitHub API to create a repository
        pass 