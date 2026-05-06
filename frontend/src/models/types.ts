export interface Project {
    project_id: string;
    project_name: string;
    project_start: string;
    project_end: string;
    company: string;
    description: string;
    project_value: number;
    area: string;
}

export interface ProjectQueryParams {
    area?: string;
    keyword?: string;
    page?: number;
    per_page?: number;
}

export interface PaginationMetadata {
    has_next: boolean;
    has_prev: boolean;
    page: number;
    pages: number;
    per_page: number;
    total: number;
}

export interface PaginatedResponse<T> {
    items: T[];
    metadata: PaginationMetadata;
}
