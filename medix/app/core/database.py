import asyncpg
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# ======================
# Connection pool config
# ======================
_pool: asyncpg.Pool = None

POOL_CONFIG = {
    "min_size": 5,
    "max_size": 10,
    "max_inactive_connection_lifetime": 1800,  # pool_recycle equivalent
    "timeout": 60,                              # pool_timeout equivalent
    "command_timeout": 20,                      # query execution timeout
    "ssl": False,                                 # disable SSL
}


# ======================
# Pool lifecycle
# ======================
async def init_pool():
    """Call this once at application startup (e.g. app lifespan)."""
    global _pool
    _pool = await asyncpg.create_pool(DATABASE_URL, **POOL_CONFIG)


async def close_pool():
    """Call this once at application shutdown."""
    global _pool
    if _pool:
        await _pool.close()
        _pool = None


def get_pool() -> asyncpg.Pool:
    if _pool is None:
        raise RuntimeError("Pool is not initialized. Call init_pool() first.")
    return _pool


# ======================
# Async connection dependency for FastAPI
# ======================
async def get_connection():
    """Yields a raw asyncpg connection (use for complex transactions)."""
    async with get_pool().acquire() as conn:
        yield conn


async def get_session():
    """
    Yields a connection scoped to a single transaction.
    Commits on success, rolls back on error — mirrors the old get_session().
    """
    async with get_pool().acquire() as conn:
        async with conn.transaction():
            try:
                yield conn
            except Exception:
                raise  # transaction auto-rolls back on exception exit


# ======================
# Helpers: query & execute
# ======================
def _row_to_dict(row: asyncpg.Record) -> dict:
    return dict(row)


async def query(sql: str, params: list = None, fetch_all: bool = False):
    """
    READ operation (SELECT).

    asyncpg uses positional placeholders ($1, $2, ...) instead of :name.
    Pass params as a list: e.g. [value1, value2]
    """
    params = params or []
    async with get_pool().acquire() as conn:
        if fetch_all:
            rows = await conn.fetch(sql, *params)
            return [_row_to_dict(r) for r in rows]
        row = await conn.fetchrow(sql, *params)
        return _row_to_dict(row) if row else None

async def query_all(sql: str, params: list = None):
    """
    READ multiple rows (SELECT many).
    """

    params = params or []

    async with get_pool().acquire() as conn:
        rows = await conn.fetch(sql, *params)

        return [_row_to_dict(row) for row in rows]

async def execute(sql: str, params: list = None, fetch_row: bool = False):
    """
    WRITE operation (INSERT, UPDATE, DELETE).

    asyncpg uses positional placeholders ($1, $2, ...) instead of :name.
    Pass params as a list: e.g. [value1, value2]
    """
    params = params or []
    async with get_pool().acquire() as conn:
        if fetch_row:
            row = await conn.fetchrow(sql, *params)
            return _row_to_dict(row) if row else None
        await conn.execute(sql, *params)