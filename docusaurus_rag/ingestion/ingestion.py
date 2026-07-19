from dataclasses import dataclass
import os
import yaml
from langchain_text_splitters import MarkdownHeaderTextSplitter
from langchain_core import documents

@dataclass
class ParsedFile:
    content: str
    path: str
    metadata: dict
    docs: list[documents.Document]

    def split(self):
        headers_to_split_on = [
            ("#", "Header 1"),
            ("##", "Header 2"),
            ("###", "Header 3"),
        ]
        markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on)

        self.docs = markdown_splitter.split_text(self.content)


@dataclass
class Ingestion():

    doc_path: str
    files_to_parse: list[str]

    def collect_files(self, dir_to_exclude: list[str] = [], file_extensions: list[str] = []):
        self.files_to_parse = []
        for root, _, files in os.walk(self.doc_path):
            if any(d in root for d in dir_to_exclude):
                continue
            for f in files:
                if f.lower().endswith(tuple(file_extensions)):
                    self.files_to_parse.append(os.path.join(root, f))


    def parse_frontmatter(self, content: str):
        """Parse YAML frontmatter from markdown content."""
        lines = content.split('\n')
        
        # Find first --- (should be at line 0)
        first_sep = -1
        for i, line in enumerate(lines):
            if line.strip() == '---':
                first_sep = i
                break
        
        if first_sep == -1:
            return {}, content
        
        # Find second ---
        second_sep = -1
        for i in range(first_sep + 1, len(lines)):
            if lines[i].strip() == '---':
                second_sep = i
                break
        
        if second_sep == -1:
            return {}, content
        
        # Extract metadata and content
        metadata_text = '\n'.join(lines[first_sep + 1:second_sep]).strip()
        body_content = '\n'.join(lines[second_sep + 1:]).strip()
        
        # Parse YAML
        try:
            metadata = yaml.safe_load(metadata_text) or {}
        except yaml.YAMLError as e:
            print(f"YAML parsing error: {e}")
            metadata = {}
        
        return metadata, body_content
    
    def parse(self, filepath: str = "") -> ParsedFile:
        try:
            with open(filepath, "r", encoding="utf-8") as file_obj:
                content = file_obj.read()
                metadata, body = self.parse_frontmatter(content)
                return ParsedFile(
                    metadata=metadata,
                    content=body,
                    path=filepath,
                    docs=[],
                )
        except Exception as e:
            print(f"Error parsing {filepath}: {e}")
            return ParsedFile(
                metadata={},
                content="",
                path=filepath,
                docs=[],
            )

    


    def read(self, dir_to_exclude: list[str] = [], file_extensions: list[str] = []):
        self.collect_files(dir_to_exclude=dir_to_exclude, file_extensions=file_extensions)
        
        parsed_files = []
        for f in self.files_to_parse:
            parsed_file = self.parse(f)
            parsed_file.split()     #split the file
            parsed_files.append(parsed_file)
            print("*" * 10)
            print(f"File: {parsed_file.path}")
            print(f"Metadata: {parsed_file.metadata}")
            print(f"Content : {parsed_file.content}")
            print(f"Splits: {parsed_file.docs}")
            print("*" * 10)

            
        return parsed_files


    
    

def hello():
    print("hello")