from typing import Annotated

from pydantic import Field

# Lowercase words joined by hyphens, such as "winter-gloves".
Slug = Annotated[str, Field(max_length=160, pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")]
