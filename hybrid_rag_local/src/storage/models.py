from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class Document:
    id: str
    title: str
    path: str
    source_type: str
    created_at: str
    metadata: Dict

@dataclass
class Chunk:
    id: str
    doc_id: str
    content: str
    order: int
    metadata: Dict

@dataclass
class Entity:
    id: str
    name: str
    type: str
    metadata: Dict

@dataclass
class Edge:
    id: str
    src_id: str
    dst_id: str
    relation_type: str
    metadata: Dict
