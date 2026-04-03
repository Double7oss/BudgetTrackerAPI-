"""Application entrypoint for the BudgetTracker FastAPI service."""

from importlib import import_module
from typing import Any

from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.auth.router import router as auth_router
from app.core.database import engine
from app.models.Base import Base
import app.models.User
import app.models.Account
import app.models.Category
import app.models.Transaction
import app.models.Budget


def _try_include_api_router(app: FastAPI) -> None:
	"""Include a central API router if one exists.

	Supported module attributes:
	- `app.api.router.router`
	- `app.api.router.api_router`
	"""
	try:
		router_module = import_module("app.api.router")
	except ModuleNotFoundError:
		return

	router_candidate: Any = getattr(router_module, "router", None)
	if not isinstance(router_candidate, APIRouter):
		router_candidate = getattr(router_module, "api_router", None)

	if isinstance(router_candidate, APIRouter):
		app.include_router(router_candidate)


Base.metadata.create_all(bind=engine)


def create_app() -> FastAPI:
	"""Build and configure the FastAPI application instance."""
	app = FastAPI(
		title="BudgetTracker API",
		description="Backend API for budget tracking and financial insights.",
		version="0.1.0",
	)

	app.add_middleware(
		CORSMiddleware,
		allow_origins=["*"],
		allow_credentials=True,
		allow_methods=["*"],
		allow_headers=["*"],
	)

	@app.get("/", tags=["System"])
	def root() -> dict[str, str]:
		return {"message": "BudgetTracker API is running"}

	@app.get("/health", tags=["System"])
	def health_check() -> dict[str, str]:
		return {"status": "ok"}

	app.include_router(auth_router)
	_try_include_api_router(app)
	return app


app = create_app()


if __name__ == "__main__":
	uvicorn = import_module("uvicorn")
	uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


