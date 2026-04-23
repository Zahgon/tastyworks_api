import aiohttp
from tastyworks.models.session import TastyAPISession


class Watchlist(object):
    """Watchlist Class"""

    def __init__(self):
        """init"""
        self.name = None
        self.group_name = None
        self.securities = {}

    @classmethod
    def from_list(cls, data: list):
        """From List

        Class Factory

        Notes:
            There is an instability issue with Tastyworks API.  Hence
            the need to catch an exceptions.  Special symbols don't have
            instrument type's at all.

            For stability & accessibility, all instrument type's are returned
            as 'instrument_type'.

        Args:
            data (list):   List of dict objects containing symbol &
                           instrument_type

        Returns:
            Watchlist:  Instance of Watchlist()
        """
        pass

    def __str__(self):
        """String Representation"""
        return str(self.__dict__)


class WatchlistGroup(object):
    """WatchlistGroup Class"""

    def __init__(self):
        """init"""
        self.watchlists = {}

    def __iter__(self):
        """Iterator"""
        return iter(self.watchlists)

    def __getitem__(self, item):
        """Subscriptor"""
        return self.watchlists[item]

    def __repr__(self):
        """Object Representation"""
        return str(self.watchlists)

    def __str__(self):
        """String Representation"""
        return str(list(self.watchlists.keys()))

    @classmethod
    async def get_watchlists(
        cls, session: TastyAPISession, public: bool = True
    ):
        """Get Watchlists

        Class Factory

        Retrieves a watchlist group (either public or private).

        Notes:
            Not all Watchlist's have group names.

        Args:
            session (TastyAPISession): A TastyAPISession object
            public (bool): Retrive public or private watchlists

        Returns:
            WatchlistGroup: Instance of WatchlistGroup()
        """
        pass
