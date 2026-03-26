# RuoYi Project Business Knowledge Summary

This document summarizes the core business logic and system functions of the RuoYi platform to serve as a knowledge base for the AI Customer Service Agent.

## 1. System Overview
RuoYi is a rapid development framework based on SpringBoot and Vue3. It provides a comprehensive set of built-in system management features, allowing developers to focus on core business logic.

## 2. Core Business Modules

### 2.1 User Management (用户管理)
- **Functions**: Create, edit, delete, and query system users.
- **Key Actions**:
  - **Reset Password**: Admin can reset any user's password via the "Reset Password" button in the user list.
  - **Status Control**: Users can be "Enabled" or "Disabled" (normal/disable).
  - **Import/Export**: Supports batch importing users from Excel and exporting the current user list.
  - **Profile**: Users can update their own nickname, phone, email, and password in the profile section.

### 2.2 Department Management (部门管理)
- **Functions**: Define the organizational structure (Company > Dept > Group).
- **Business Rule**: Supports tree-structured display and data-level permission control.

### 2.3 Role & Permission (角色与权限)
- **Role Management**: Define roles (e.g., Admin, Common User) and assign menu permissions.
- **Menu Management**: Configure system menus, buttons, and specific permission identifiers (e.g., `system:user:add`).
- **Data Scope**: Roles can be restricted to see data only from their own department, subordinate departments, or specific custom scopes.

### 2.4 System Configuration (参数管理)
- **Functions**: Manage dynamic system parameters without code changes.
- **Example**: `sys.user.initPassword` defines the default password when creating a new user.

### 2.5 Dictionary Management (字典管理)
- **Functions**: Maintain fixed data sets used in dropdowns (e.g., User Gender, Notice Type, Status).

### 2.6 Post Management (岗位管理)
- **Functions**: Configure job titles/positions within the organization.

### 2.7 Notice & Announcement (通知公告)
- **Functions**: Publish system-wide notices for users to view.

## 3. System Monitoring & Maintenance

### 3.1 Logs
- **Operation Logs**: Tracks every action taken by users (who, when, what, status).
- **Login Logs**: Tracks login attempts, including success/failure and IP addresses.

### 3.2 Monitoring Tools
- **Online Users**: View currently active sessions and force-logout users if necessary.
- **Job Scheduling**: Schedule and monitor recurring tasks (Quartz).
- **Server/Cache**: Real-time monitoring of CPU, RAM, Disk, and Redis cache stats.

## 4. AI Agent Context

### 4.1 Knowledge Retrieval (RAG)
- The agent uses a **Retrieval-Augmented Generation (RAG)** pipeline.
- **Knowledge Sources**: Documents are stored in `ruoyi-aiagent/knowledge-docs/` (supports `.md`, `.txt`, `.pdf`).
- **Fallback Mechanism**: If the retrieval service fails, the agent automatically falls back to a "pure chat" mode using the LLM's base knowledge.

### 4.2 Technical Architecture
- **Python Service**: Handles document embedding and similarity search (FastAPI + LangChain + Chroma).
- **Java Service**: Manages the main chat flow and integrates retrieval results into the prompt context.

## 5. Frequently Asked Questions (FAQ) Logic
The system supports a hybrid approach for answering:
1. **FAQ Matches**: Matches against a predefined set of questions/answers.
2. **Document Retrieval**: Searches through the `knowledge-docs` for relevant snippets.
3. **Conversational AI**: Synthesizes a final answer based on the retrieved context and user query.
