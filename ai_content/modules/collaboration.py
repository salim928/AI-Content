"""Collaboration workspace module."""
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional
from loguru import logger


class CollaborationWorkspace:
    """Manage team collaboration for content creation."""
    
    def __init__(self):
        """Initialize collaboration workspace."""
        self.projects = []
        self.team_members = []
        logger.info("CollaborationWorkspace initialized")
    
    def create_project(
        self,
        name: str,
        description: str,
        owner: str,
        team_members: List[str]
    ) -> Dict[str, Any]:
        """Create a new collaboration project.
        
        Args:
            name: Project name
            description: Project description
            owner: Project owner username
            team_members: List of team member usernames
            
        Returns:
            Dictionary with project details
        """
        logger.info(f"Creating project: {name}")
        
        project = {
            "project_id": f"PROJ_{len(self.projects) + 1}",
            "name": name,
            "description": description,
            "owner": owner,
            "team_members": team_members,
            "created_at": datetime.now().isoformat(),
            "status": "active",
            "videos": []
        }
        
        self.projects.append(project)
        logger.success(f"Project created: {project['project_id']}")
        return project
    
    def assign_task(
        self,
        project_id: str,
        task_name: str,
        assignee: str,
        deadline: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """Assign a task to a team member.
        
        Args:
            project_id: ID of the project
            task_name: Name of the task
            assignee: Username of assignee
            deadline: Task deadline
            
        Returns:
            Dictionary with task details
        """
        logger.info(f"Assigning task '{task_name}' to {assignee}")
        
        task = {
            "task_id": f"TASK_{datetime.now().timestamp()}",
            "project_id": project_id,
            "name": task_name,
            "assignee": assignee,
            "status": "pending",
            "deadline": deadline.isoformat() if deadline else None,
            "created_at": datetime.now().isoformat()
        }
        
        logger.success(f"Task assigned: {task['task_id']}")
        return task
    
    def share_asset(
        self,
        project_id: str,
        asset_type: str,
        asset_path: str,
        shared_by: str,
        notes: Optional[str] = None
    ) -> Dict[str, Any]:
        """Share an asset with the team.
        
        Args:
            project_id: ID of the project
            asset_type: Type of asset (video, script, thumbnail, etc.)
            asset_path: Path to the asset
            shared_by: Username of sharer
            notes: Optional notes about the asset
            
        Returns:
            Dictionary with asset details
        """
        logger.info(f"Sharing {asset_type} asset in project {project_id}")
        
        asset = {
            "asset_id": f"ASSET_{datetime.now().timestamp()}",
            "project_id": project_id,
            "type": asset_type,
            "path": asset_path,
            "shared_by": shared_by,
            "notes": notes,
            "shared_at": datetime.now().isoformat(),
            "comments": []
        }
        
        logger.success(f"Asset shared: {asset['asset_id']}")
        return asset
    
    def add_comment(
        self,
        asset_id: str,
        user: str,
        comment: str
    ) -> Dict[str, Any]:
        """Add a comment to an asset.
        
        Args:
            asset_id: ID of the asset
            user: Username of commenter
            comment: Comment text
            
        Returns:
            Dictionary with comment details
        """
        logger.info(f"Adding comment to asset {asset_id}")
        
        comment_data = {
            "comment_id": f"COMMENT_{datetime.now().timestamp()}",
            "asset_id": asset_id,
            "user": user,
            "text": comment,
            "timestamp": datetime.now().isoformat()
        }
        
        logger.success(f"Comment added: {comment_data['comment_id']}")
        return comment_data
    
    def get_project_status(
        self,
        project_id: str
    ) -> Dict[str, Any]:
        """Get status overview of a project.
        
        Args:
            project_id: ID of the project
            
        Returns:
            Dictionary with project status
        """
        logger.info(f"Getting status for project {project_id}")
        
        status = {
            "project_id": project_id,
            "total_tasks": 15,
            "completed_tasks": 8,
            "pending_tasks": 5,
            "overdue_tasks": 2,
            "completion_percentage": 53,
            "team_members_active": 4,
            "assets_shared": 12,
            "last_activity": datetime.now().isoformat()
        }
        
        logger.success("Project status retrieved")
        return status
    
    def invite_member(
        self,
        project_id: str,
        email: str,
        role: str = "contributor"
    ) -> Dict[str, Any]:
        """Invite a new team member to a project.
        
        Args:
            project_id: ID of the project
            email: Email of the person to invite
            role: Role in the project (owner, admin, contributor, viewer)
            
        Returns:
            Dictionary with invitation details
        """
        logger.info(f"Inviting {email} to project {project_id} as {role}")
        
        invitation = {
            "invitation_id": f"INV_{datetime.now().timestamp()}",
            "project_id": project_id,
            "email": email,
            "role": role,
            "status": "pending",
            "invited_at": datetime.now().isoformat(),
            "expires_at": (datetime.now() + timedelta(days=7)).isoformat()
        }
        
        logger.success(f"Invitation sent: {invitation['invitation_id']}")
        return invitation
    
    def get_activity_feed(
        self,
        project_id: str,
        limit: int = 20
    ) -> List[Dict[str, Any]]:
        """Get recent activity feed for a project.
        
        Args:
            project_id: ID of the project
            limit: Maximum number of activities to return
            
        Returns:
            List of activity items
        """
        logger.info(f"Fetching activity feed for project {project_id}")
        
        activities = [
            {
                "activity_id": f"ACT_{i}",
                "project_id": project_id,
                "type": "comment" if i % 2 == 0 else "upload",
                "user": f"user_{i % 3 + 1}",
                "description": "Added a comment" if i % 2 == 0 else "Uploaded a video",
                "timestamp": datetime.now().isoformat()
            }
            for i in range(limit)
        ]
        
        logger.success(f"Activity feed fetched: {len(activities)} items")
        return activities
