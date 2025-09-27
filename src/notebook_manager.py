"""
Notebook management module
Handles notebook creation, loading, and management
"""
import os
import json
from typing import Dict, List, Optional
import uuid
from datetime import datetime


class NotebookManager:
    def __init__(self, notebooks_dir: str = "notebooks"):
        self.notebooks_dir = notebooks_dir
        os.makedirs(notebooks_dir, exist_ok=True)
    
    def create_notebook(self, name: str) -> str:
        """Create a new notebook with the given name"""
        # Generate a unique ID for the notebook
        notebook_id = str(uuid.uuid4())
        notebook_path = os.path.join(self.notebooks_dir, notebook_id)
        
        # Create the notebook directory
        os.makedirs(notebook_path, exist_ok=True)
        
        # Create metadata
        metadata = {
            "id": notebook_id,
            "name": name,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "sources": []
        }
        
        # Save metadata
        with open(os.path.join(notebook_path, "metadata.json"), "w") as f:
            json.dump(metadata, f, indent=2)
        
        # Create empty chunks file
        with open(os.path.join(notebook_path, "chunks.json"), "w") as f:
            json.dump([], f)
        
        return notebook_id
    
    def get_notebook(self, notebook_id: str) -> Optional[Dict]:
        """Retrieve a notebook by ID"""
        notebook_path = os.path.join(self.notebooks_dir, notebook_id)
        metadata_path = os.path.join(notebook_path, "metadata.json")
        
        if not os.path.exists(metadata_path):
            return None
        
        with open(metadata_path, "r") as f:
            metadata = json.load(f)
        
        return metadata
    
    def list_notebooks(self) -> List[Dict]:
        """List all available notebooks"""
        notebooks = []
        for notebook_dir in os.listdir(self.notebooks_dir):
            notebook_path = os.path.join(self.notebooks_dir, notebook_dir)
            if os.path.isdir(notebook_path):
                metadata_path = os.path.join(notebook_path, "metadata.json")
                if os.path.exists(metadata_path):
                    with open(metadata_path, "r") as f:
                        metadata = json.load(f)
                        notebooks.append(metadata)
        
        return notebooks
    
    def delete_notebook(self, notebook_id: str) -> bool:
        """Delete a notebook by ID"""
        import shutil
        notebook_path = os.path.join(self.notebooks_dir, notebook_id)
        
        if os.path.exists(notebook_path):
            shutil.rmtree(notebook_path)
            return True
        
        return False
    
    def update_notebook(self, notebook_id: str, **updates) -> bool:
        """Update notebook metadata"""
        notebook = self.get_notebook(notebook_id)
        if not notebook:
            return False
        
        # Update the metadata
        for key, value in updates.items():
            notebook[key] = value
        
        # Update the updated_at timestamp
        notebook["updated_at"] = datetime.now().isoformat()
        
        # Save the updated metadata
        notebook_path = os.path.join(self.notebooks_dir, notebook_id)
        metadata_path = os.path.join(notebook_path, "metadata.json")
        
        with open(metadata_path, "w") as f:
            json.dump(notebook, f, indent=2)
        
        return True
    
    def add_source(self, notebook_id: str, source_path: str, source_type: str = "document") -> bool:
        """Add a source to a notebook"""
        notebook = self.get_notebook(notebook_id)
        if not notebook:
            return False
        
        # Add the source to the sources list
        source_info = {
            "path": source_path,
            "type": source_type,
            "added_at": datetime.now().isoformat()
        }
        
        notebook["sources"].append(source_info)
        
        # Update the notebook
        return self.update_notebook(notebook_id, sources=notebook["sources"])


# Global instance
notebook_manager = NotebookManager()


def get_notebook_manager():
    return notebook_manager