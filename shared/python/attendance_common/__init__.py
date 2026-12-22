"""Shared runtime utilities for the attendance system."""
import os as _os

if _os.environ.get("AWS_LAMBDA_FUNCTION_NAME"):
    # Sprint: X-Ray subsegments for DynamoDB, S3, Rekognition and SQS calls.
    try:
        from aws_xray_sdk.core import patch as _xray_patch

        _xray_patch(("boto3", "botocore"))
    except ImportError:  # SDK layer not attached (local runs, unit tests)
        pass

from .config import get_settings
from .responses import error, ok
from .tz import now_ist, parse_hhmm, to_iso, today_ist

__all__ = ["error", "get_settings", "now_ist", "ok", "parse_hhmm", "to_iso", "today_ist"]
