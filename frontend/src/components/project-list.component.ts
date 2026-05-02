import { IComponentOptions, IController, ITimeoutService } from 'angular';
import { Project, ProjectQueryParams } from '../models/types';
import { ProjectService } from '../services/project.service';
import template from './project-list.template.html?raw';

class ProjectListController implements IController {
    static $inject = ['ProjectService', '$timeout'];
    
    projects: Project[] = [];
    loading = false;
    filters: ProjectQueryParams = {
        page: 1,
        per_page: 10,
        keyword: '',
        area: ''
    };
    
    private filterTimeout?: any;

    constructor(
        private projectService: ProjectService,
        private $timeout: ITimeoutService
    ) {}

    $onInit() {
        this.loadProjects();
    }

    loadProjects() {
        this.loading = true;
        this.projectService.getProjects(this.filters)
            .then((response) => {
                this.projects = response.data;
            })
            .catch((error) => {
                console.error('Error loading projects:', error);
            })
            .finally(() => {
                this.loading = false;
            });
    }

    onFilterChange() {
        if (this.filterTimeout) {
            this.$timeout.cancel(this.filterTimeout);
        }
        
        this.filterTimeout = this.$timeout(() => {
            this.filters.page = 1;
            this.loadProjects();
        }, 500);
    }

    changePage(newPage: number) {
        this.filters.page = newPage;
        this.loadProjects();
    }
}

export const ProjectListComponent: IComponentOptions = {
    template: template,
    controller: ProjectListController
};
