from marshmallow import Schema, fields, validate, EXCLUDE

class ProjectQuerySchema(Schema):
    class Meta:
        unknown = EXCLUDE  # Ignore extra params safely

    # TODO email clarification whether Area is optional/mandatory
    area = fields.Str(required=False, validate=validate.Length(min=1))
    keyword = fields.Str(required=False)
    
    page = fields.Int(required=False, validate=validate.Range(min=1))
    per_page = fields.Int(required=False, validate=validate.Range(min=1, max=100))

class ProjectResponseSchema(Schema):
    project_name = fields.Str()
    project_start = fields.Str() # Keep as string for legacy compatibility
    project_end = fields.Str()
    company = fields.Str()
    description = fields.Str()
    project_value = fields.Int()
    area = fields.Str()
