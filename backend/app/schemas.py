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
    project_id = fields.Str()
    project_name = fields.Str()
    project_start = fields.Str() # Keep as string for legacy compatibility
    project_end = fields.Str()
    company = fields.Str()
    description = fields.Str()
    project_value = fields.Int()
    area = fields.Str()

class PaginationMetadataSchema(Schema):
    total = fields.Int()
    pages = fields.Int()
    page = fields.Int()
    per_page = fields.Int()
    has_next = fields.Bool()
    has_prev = fields.Bool()

class ProjectListResponseSchema(Schema):
    items = fields.Nested(ProjectResponseSchema, many=True)
    metadata = fields.Nested(PaginationMetadataSchema)

class ProjectDetailSchema(Schema):
    # More detailed schema for a single project resource
    project_id = fields.Str()
    project_name = fields.Str()
    project_start = fields.Str()
    project_end = fields.Str()
    description = fields.Str()
    project_value = fields.Int()
    
    # Nested/Method fields for relations
    company = fields.Method("get_company_name")
    areas = fields.Method("get_areas")

    def get_company_name(self, obj):
        return obj.company.company_name if obj.company else None

    def get_areas(self, obj):
        return [a.area for a in obj.areas]
