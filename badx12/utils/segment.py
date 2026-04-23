# -*- coding: utf-8 -*-
import pprint as pp

from badx12._settings import DocumentSettings

from .element import Element


class Segment(object):
    def __init__(self):
        self.field_count = 0
        self.fields = []
        self.id = Element()
        self.element_separator = DocumentSettings.element_separator
        self.segment_terminator = DocumentSettings.segment_terminator
        self.sub_element_separator = DocumentSettings.sub_element_separator

    def validate(self, report):
        """
        Validate the segment by validating all elements.
        :param report: the validation report to append errors.
        """
        for field in self.fields:
            field.validate(report)

    def format_as_edi(self, document_configuration):
        """Format the segment into an EDI string"""
        pass

    def _all_fields_empty(self):
        """determine if all fields are empty"""
        pass

    def _get_fields_as_string(self, out):
        """processes all the fields in the segment and returns the string representation"""
        pass

    def _add_separators_to_fields(self, index, out):
        """adds field separators to all the element strings"""
        pass

    def _add_segment_terminator(self, out):
        """Adds the segment terminator to the segment string"""
        pass

    def to_dict(self):
        return {
            "field_count": self.field_count,
            "fields": [field.to_dict() for field in self.fields],
            "element_separator": self.element_separator,
            "segment_terminator": self.segment_terminator,
            "sub_element_separator": self.sub_element_separator,
        }

    def __str__(self):
        """Return the segment as a string"""
        out = ""
        if self._all_fields_empty():
            return out
        out = self._get_fields_as_string(out)
        return out
