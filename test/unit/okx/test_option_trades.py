"""Verify that the two documented OKX option trades methods use distinct routes."""

import unittest
from unittest.mock import patch

from okx.MarketData import MarketAPI
from okx.PublicData import PublicAPI


class TestOptionTradesEndpoints(unittest.TestCase):
    def test_market_option_trades_uses_instrument_family_endpoint(self):
        response = {'code': '0', 'data': [{'vol24h': '123', 'tradeInfo': []}]}
        with MarketAPI(flag='0') as api, patch.object(api, 'get') as mock_get:
            mock_get.return_value.json.return_value = response
            result = api.get_option_trades(instFamily='BTC-USD')

            self.assertEqual(
                mock_get.call_args.args[0],
                '/api/v5/market/option/instrument-family-trades?instFamily=BTC-USD',
            )
            self.assertEqual(result, response)

    def test_public_option_trades_keeps_existing_endpoint(self):
        response = {'code': '0', 'data': [{'instId': 'BTC-USD-261225-80000-C'}]}
        with PublicAPI(flag='0') as api, patch.object(api, 'get') as mock_get:
            mock_get.return_value.json.return_value = response
            result = api.get_option_trades(instFamily='BTC-USD', optType='C')

            self.assertEqual(
                mock_get.call_args.args[0],
                '/api/v5/public/option-trades?instFamily=BTC-USD&optType=C',
            )
            self.assertEqual(result, response)
