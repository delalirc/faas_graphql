from strawberry.fastapi import GraphQLRouter

from app.graphql.schema import schema

router = GraphQLRouter(path="/graphql", schema=schema, graphql_ide="graphiql")
