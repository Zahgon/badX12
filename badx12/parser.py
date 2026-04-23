# -*- coding: utf-8 -*-
from pathlib import Path

from badx12.document import EDIDocument
from badx12.utils import Element, InterchangeHeader, Segment
from badx12.utils.errors import InvalidFileTypeError, SegmentTerminatorNotFoundError
from badx12.utils.group import Group, GroupHeader, GroupTrailer
from badx12.utils.transaction_set import (
    TransactionSet,
    TransactionSetHeader,
    TransactionSetTrailer,
)


class Parser:
    def __init__(self, document=None):
        """Create a new Parser
        :param document:  The text or file to parse into an EDI document.
        """
        self.document = EDIDocument()
        self.document_text = document

        if document is not None:
            self.parse_document(document)

    def parse_document(self, document):
        """Parse the text document into an object
        :param document:  The text or file to parse into an EDI document.
        """
        pass

    def _validate_document(self, document):
        pass

    def _parse_interchange_header(self):
        """Parse the interchange header segment"""
        pass

    def _separate_and_route_segments(self):
        """Handles separating all the segments"""
        pass

    def _route_segment_to_parser(self, segment):
        """Take a generic segment and determine what segment to parse it as
        :param segment:
        """
        pass

    def _parse_segment(self, segment, segment_field_list):
        """Generically parse segments
        :param segment: the segment to insert the values.
        :param segment_field_list: the list of segments to parse.
        """
        pass

    def _create_generic_element(self, index, value):
        """
        Create a generic element based on the data found. Populate all the
        fields so that validation will pass.
        :param index: the position of the element for providing a name.
        :param value: the content for the element being created.
        :return: a generic element.
        """
        pass

    def _parse__unknown_segment(self, segment, segmentFieldList):
        """Generically parse unknown segments by creating a
        new element and appending it to the segment.
        :param segment: the segment to append the values.
        :param segmentFieldList: the list of segments to parse.
        """
        pass

    def _parse_group_header(self, segment):
        """Parse the group header"""
        pass

    def _parse_group_trailer(self, segment):
        """Parse the group trailer"""
        pass

    def _parse_interchange_trailer(self, segment):
        """Parse the interchange trailer segment"""
        pass

    def _parse_transaction_set_header(self, segment):
        """Parse transaction set header
        Creates a new transaction set and set it as the current transaction set.
        """
        pass

    def _parse_transaction_set_trailer(self, segment):
        """Parse the transaction set trailer.
        Adds the completed transaction to a edi document.
        """
        pass

    def _parse_unknown_body(self, segment):
        pass
