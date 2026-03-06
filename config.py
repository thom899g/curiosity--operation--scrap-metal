"""
Configuration module for Operation Scrap Metal trading system.
Centralized configuration management with validation.
"""
import os
from dataclasses import dataclass, field
from typing import Optional, Dict, Any
from decimal import Decimal
import logging

# Type aliases for clarity
ExchangeID = str
Symbol = str

@dataclass
class TradingConfig:
    """Hyper-conservative trading configuration"""
    # Core mission parameters
    INITIAL_STAKE: Decimal = Decimal('9.09')
    TARGET_ROI: Decimal = Decimal('3.0')  # 300% as multiplier
    MISSION_DURATION_HOURS: int = 48
    MAX_POSITION_SIZE_PCT: Decimal = Decimal('0.15')  # 15% max per trade
    MIN_POSITION_SIZE_PCT: Decimal = Decimal('0.05')  # 5% minimum per trade
    
    # Risk management
    STOP_LOSS_PCT: Decimal = Decimal('1.5')  # 1.5% max loss
    TAKE_PROFIT_PCT: Decimal = Decimal('3.0')  # 3% target profit
    MAX_DAILY_LOSS_PCT: Decimal = Decimal('5.0')  # 5% max daily drawdown
    COOLDOWN_MINUTES_AFTER_LOSS: int = 30
    
    # Exchange configuration (Binance chosen for reliability)
    EXCHANGE_ID: ExchangeID = "binance"
    SYMBOL: Symbol = "DOGE/USDT"  # Example volatile memecoin
    TIME_FRAME: str = "5m"  # 5-minute candles
    API_TIMEOUT_MS: int = 5000
    
    # Firebase configuration
    FIRESTORE_COLLECTION: str = "scrap_metal_trades"
    STATE_DOCUMENT: str = "mission_state"
    
    # Logging
    LOG_LEVEL: int = logging.INFO
    LOG_FORMAT: str = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    def validate(self) -> None:
        """Validate configuration values"""
        assert self.INITIAL_STAKE > Decimal('0'), "Stake must be positive"
        assert self.TARGET_ROI