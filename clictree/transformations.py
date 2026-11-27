"""Classes that transform a data item"""
from typing import Any

from midom.validation import Deidentifier
from clictree.core import Transformation
from clictree.data_items import Instance


class DICOMDeidentifier(Transformation[Instance, Instance]):

    def __init__(self, deidentifier: Deidentifier):
        self.deidentifier = deidentifier

    def transform(self, input_data: Instance) -> Instance:
        return self.deidentifier.deidentify(input_data)


class Identity(Transformation[Any, Any]):
    """Let data through unaltered.

    All other transformation child classes are in clictree.transformations. This one
    is an exception as it is part of the default Channel implementation below
    """

    def transform(self, input_data: Any) -> Any:
        return input_data
