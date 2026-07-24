from pydantic import BaseModel, Field

class Weather(BaseModel):
    city: str = Field(..., description="城市名称")
    temperature: float = Field(..., description="温度，单位为摄氏度")
    condition: str = Field(..., description="天气状况，例如晴天、雨天等")