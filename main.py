import asyncio
import logging
from handlers import commands, echo
from config import bot, dp


dp.include_router(router=commands.router_commands)

# Эхо
dp.include_router(router=echo.router_echo)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))