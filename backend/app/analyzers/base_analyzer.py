from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

# from app.models.analysis_result import AnalysisResult
# from app.models.metadata_signature import MetadataSignature


class BaseAnalyzer(ABC):
    
    @abstractmethod
    def extract_metadata(self, file_path: Path) -> dict[str, Any]:
        """ Extracts the metadata tags and file properties from a given file

        Args:
            file_path (Path): path to target file

        Returns:
            dict[str, Any]: dict containing the extracted tags and metadata keys & values 
        """
        pass