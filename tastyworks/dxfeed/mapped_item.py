import abc
import logging

from tastyworks.dxfeed import mapper as mapper

LOGGER = logging.getLogger(__name__)


class MappedItem(object):
    __metaclass__ = abc.ABCMeta

    DXFEED_TEXT = None

    def _map_data(self, data) -> list:
        pass

    def _process_fields(self, data_dict: dict):
        """
        Used to post-process fields in the element's dictionary.
        e.g. convert Unix time to datetimes
        """
        pass

    def __init__(self, data=None):
        if data:
            self.data = self._map_data(data)
        self.keys = None
