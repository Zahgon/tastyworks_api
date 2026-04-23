from datetime import date
from decimal import Decimal
from enum import Enum

from dataclasses import dataclass

from tastyworks.models.security import Security
from tastyworks.models.underlying import UnderlyingType


class OptionType(Enum):
    PUT = 'P'
    CALL = 'C'


@dataclass
class Option(Security):
    ticker: str
    expiry: date
    strike: Decimal
    option_type: OptionType
    underlying_type: UnderlyingType
    quantity: int = 1

    def _get_underlying_type_string(self, underlying_type: UnderlyingType):
        pass

    def get_occ2010_symbol(self):
        strike_int, strike_dec = divmod(self.strike, 1)
        strike_int = int(round(strike_int, 5))
        strike_dec = int(round(strike_dec, 3) * 1000)

        res = '{ticker}{exp_date}{type}{strike_int}{strike_dec}'.format(
            ticker=self.ticker[0:6].ljust(6),
            exp_date=self.expiry.strftime('%y%m%d'),
            type=self.option_type.value,
            strike_int=str(strike_int).zfill(5),
            strike_dec=str(strike_dec).zfill(3)
        )
        return res

    def get_dxfeed_symbol(self):
        pass

    def to_tasty_json(self):
        res = {
            'instrument-type': f'{self.underlying_type.value} Option',
            'symbol': self.get_occ2010_symbol(),
            'quantity': self.quantity
        }
        return res
