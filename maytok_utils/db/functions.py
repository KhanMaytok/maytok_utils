from django.db import models

from maytok_utils.db.connections import check_postgresql_18

__all__ = ["UUIDv7Native", "UUIDExtractTimestampNative"]


class UUIDv7Native(models.Func):
    function = "uuidv7"
    output_field = models.UUIDField()

    def __init__(self, *args, **kwargs):
        check_postgresql_18()
        super().__init__(*args, **kwargs)


class UUIDExtractTimestampNative(models.Func):
    function = "uuid_extract_timestamp"
    output_field = models.DateTimeField()

    def __init__(self, *args, **kwargs):
        check_postgresql_18()
        super().__init__(*args, **kwargs)
