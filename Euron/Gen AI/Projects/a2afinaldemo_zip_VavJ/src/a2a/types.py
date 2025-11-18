from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Union
from enum import Enum

# Role enum (define early so Message can use it)
class Role(str, Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"

# Add lowercase aliases so code using Role.user works
try:
    Role.user = Role.USER
    Role.system = Role.SYSTEM
    Role.assistant = Role.ASSISTANT
    Role.tool = Role.TOOL
except Exception:
    pass

# Basic Part used inside Message.parts
@dataclass
class Part:
    key: str
    data: Any = None
    meta: Dict[str, Any] = field(default_factory=dict)

# TextPart used elsewhere
@dataclass
class TextPart:
    text: str
    language: Optional[str] = None
    confidence: Optional[float] = None
    meta: Dict[str, Any] = field(default_factory=dict)

# DataPart / Part-like helpers
@dataclass
class DataPart:
    name: str
    content: Union[str, bytes, Dict[str, Any], List[Any]] = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

# The Message class the app expects (note `data` included)
@dataclass
class Message:
    message_id: str
    role: Role = Role.SYSTEM
    parts: List[Part] = field(default_factory=list)
    data: Any = None

# Task used by orchestrator
@dataclass
class Task:
    id: str
    payload: Optional[Dict[str, Any]] = field(default_factory=dict)

# Agent-related shims
@dataclass
class AgentCapabilities:
    names: List[str] = field(default_factory=list)
    description: Optional[str] = None

@dataclass
class AgentCard:
    id: str
    name: str
    skills: List[str] = field(default_factory=list)
    capabilities: Optional[AgentCapabilities] = None
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class AgentSkill:
    name: str
    description: Optional[str] = None
    params: Dict[str, Any] = field(default_factory=dict)

# Transport protocol + config
class TransportProtocol(str, Enum):
    HTTP = "http"
    WEBSOCKET = "websocket"
    GRPC = "grpc"
    LOCAL = "local"

@dataclass
class TransportConfig:
    protocol: TransportProtocol = TransportProtocol.HTTP
    host: str = "localhost"
    port: int = 0
    extra: Dict[str, Any] = field(default_factory=dict)
